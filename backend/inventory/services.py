
from django.db import transaction
from django.db.models import F, Sum
from decimal import Decimal

from .models import StockLedger, StockLevel
def calculate_weighted_average_cost(
    company,
    product,
    new_quantity,
    new_unit_cost
):
    stock_summary = StockLevel.objects.filter(
        company=company,
        product=product
    ).aggregate(
        total_quantity=Sum('quantity_on_hand')
    )

    current_quantity = stock_summary['total_quantity'] or 0

    current_cost = Decimal(str(product.cost_price))

    if current_quantity <= 0:
        return new_unit_cost.quantize(Decimal('0.01'))

    total_quantity = current_quantity + new_quantity

    total_cost = (
        Decimal(current_quantity) * current_cost
        + Decimal(new_quantity) * new_unit_cost
    )

    return (
        total_cost / Decimal(total_quantity)
    ).quantize(Decimal('0.01'))
@transaction.atomic
def record_stock_movement(
    company,
    product,
    warehouse,
    transaction_type,
    quantity,
    direction,
    unit_cost=0,
    supplier=None,
    reference='',
    notes=''
):
    # Check company ownership
    if product.company_id != company.id:
        raise ValueError("Product does not belong to this company.")

    if warehouse.company_id != company.id:
        raise ValueError("Warehouse does not belong to this company.")

    if supplier and supplier.company_id != company.id:
        raise ValueError("Supplier does not belong to this company.")

    # Validate quantity
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if direction not in ['IN', 'OUT']:
        raise ValueError("Direction must be IN or OUT.")

    # Get or create the stock balance row
    stock_level, created = StockLevel.objects.get_or_create(
        company=company,
        product=product,
        warehouse=warehouse,
        defaults={'quantity_on_hand': 0}
    )

    # Lock the stock balance before updating it
    stock_level = StockLevel.objects.select_for_update().get(
        pk=stock_level.pk
    )

    # Calculate new stock quantity
    if direction == 'IN':
        new_quantity = stock_level.quantity_on_hand + quantity
    else:
        new_quantity = stock_level.quantity_on_hand - quantity

    # Check negative stock setting
    if new_quantity < 0 and not company.allow_negative_stock:
        raise ValueError("Insufficient stock in this warehouse.")
    # Calculate weighted average cost for new purchases
        # Calculate weighted average cost for new purchases
    if transaction_type == 'PURCHASE_IN' and direction == 'IN':

        new_average_cost = calculate_weighted_average_cost(
            company=company,
            product=product,
            new_quantity=quantity,
            new_unit_cost=Decimal(str(unit_cost))
        )

        product.cost_price = new_average_cost
        product.save(update_fields=['cost_price'])

    # Create immutable ledger entry
    ledger_entry = StockLedger.objects.create(
        company=company,
        product=product,
        warehouse=warehouse,
        supplier=supplier,
        transaction_type=transaction_type,
        quantity=quantity,
        direction=direction,
        unit_cost=unit_cost,
        reference=reference,
        notes=notes
    )

    # Update current stock balance
    StockLevel.objects.filter(pk=stock_level.pk).update(
        quantity_on_hand=F('quantity_on_hand') + (
            quantity if direction == 'IN' else -quantity
        )
    )

    return ledger_entry

@transaction.atomic
def transfer_stock(
    company,
    product,
    source_warehouse,
    destination_warehouse,
    quantity,
    reference='',
    notes=''
):
    # Validate company ownership
    if product.company_id != company.id:
        raise ValueError("Product does not belong to this company.")

    if source_warehouse.company_id != company.id:
        raise ValueError("Source warehouse does not belong to this company.")

    if destination_warehouse.company_id != company.id:
        raise ValueError("Destination warehouse does not belong to this company.")

    # Prevent transfer to the same warehouse
    if source_warehouse.id == destination_warehouse.id:
        raise ValueError("Source and destination warehouses must be different.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    # Create stock rows if they don't exist
    StockLevel.objects.get_or_create(
        company=company,
        product=product,
        warehouse=source_warehouse,
        defaults={'quantity_on_hand': 0}
    )

    StockLevel.objects.get_or_create(
        company=company,
        product=product,
        warehouse=destination_warehouse,
        defaults={'quantity_on_hand': 0}
    )

    # Lock both stock rows in a consistent order
    stock_levels = list(
        StockLevel.objects.select_for_update()
        .filter(
            company=company,
            product=product,
            warehouse__in=[source_warehouse, destination_warehouse]
        )
        .order_by('id')
    )

    stock_by_warehouse = {
        level.warehouse_id: level for level in stock_levels
    }

    source_stock = stock_by_warehouse[source_warehouse.id]
    destination_stock = stock_by_warehouse[destination_warehouse.id]

    # Check available stock
    if (
        source_stock.quantity_on_hand < quantity
        and not company.allow_negative_stock
    ):
        raise ValueError("Insufficient stock in the source warehouse.")

    # Update both warehouse balances
    source_stock.quantity_on_hand -= quantity
    destination_stock.quantity_on_hand += quantity

    source_stock.save(update_fields=['quantity_on_hand', 'updated_at'])
    destination_stock.save(update_fields=['quantity_on_hand', 'updated_at'])

    # Create the outgoing ledger entry
    outgoing_entry = StockLedger.objects.create(
        company=company,
        product=product,
        warehouse=source_warehouse,
        transaction_type='TRANSFER',
        quantity=quantity,
        direction='OUT',
        unit_cost=product.cost_price,
        reference=reference,
        notes=notes
    )

    # Create the incoming ledger entry
    incoming_entry = StockLedger.objects.create(
        company=company,
        product=product,
        warehouse=destination_warehouse,
        transaction_type='TRANSFER',
        quantity=quantity,
        direction='IN',
        unit_cost=product.cost_price,
        reference=reference,
        notes=notes
    )

    return outgoing_entry, incoming_entry
