
from rest_framework import viewsets
from accounts.permissions import IsAdminOrManagerForWrite
from accounts.permissions import IsCompanyStaff

from django.db.models import Sum
from products.models import Product
from inventory.models import StockLevel

from .models import StockLedger
from .serializers import StockLedgerSerializer

from rest_framework import status
from rest_framework.response import Response

from companies.models import Company
from products.models import Product
from warehouses.models import Warehouse
from suppliers.models import Supplier

from .services import record_stock_movement
from .serializers import (
    StockMovementSerializer,
    StockTransferSerializer,
    StockReturnSerializer
)

from rest_framework.views import APIView
from django.shortcuts import get_object_or_404


class StockLedgerViewSet(viewsets.ReadOnlyModelViewSet):

    serializer_class = StockLedgerSerializer
    permission_classes = [IsCompanyStaff]

    def get_queryset(self):
        company = self.request.user.profile.company

        return StockLedger.objects.filter(
            company=company
        ).select_related(
            'product',
            'warehouse',
            'supplier'
        ).order_by('-created_at')
class PurchaseInView(APIView):

    permission_classes = [IsAdminOrManagerForWrite]

    def post(self, request):

        serializer = StockMovementSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        company = request.user.profile.company
        data = serializer.validated_data

        # Get product belonging to this company
        product = get_object_or_404(
            Product,
            id=data['product'],
            company=company
        )

        # Get warehouse belonging to this company
        warehouse = get_object_or_404(
            Warehouse,
            id=data['warehouse'],
            company=company
        )

        # Get supplier if provided
        supplier = None

        if data.get('supplier'):
            supplier = get_object_or_404(
                Supplier,
                id=data['supplier'],
                company=company
            )

        try:
            ledger_entry = record_stock_movement(
                company=company,
                product=product,
                warehouse=warehouse,
                transaction_type='PURCHASE_IN',
                quantity=data['quantity'],
                direction='IN',
                unit_cost=data['unit_cost'],
                supplier=supplier,
                reference=data.get('reference', ''),
                notes=data.get('notes', '')
            )

        except ValueError as error:
            return Response(
                {'error': str(error)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                'message': 'Purchase recorded successfully!',
                'transaction_id': ledger_entry.id,
                'product': product.name,
                'warehouse': warehouse.name,
                'quantity_added': ledger_entry.quantity
            },
            status=status.HTTP_201_CREATED
        )
class SaleOutView(APIView):

    permission_classes = [IsAdminOrManagerForWrite]

    def post(self, request):

        serializer = StockMovementSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        company = request.user.profile.company
        data = serializer.validated_data

        product = get_object_or_404(
            Product,
            id=data['product'],
            company=company
        )

        warehouse = get_object_or_404(
            Warehouse,
            id=data['warehouse'],
            company=company
        )

        supplier = None

        if data.get('supplier'):
            supplier = get_object_or_404(
                Supplier,
                id=data['supplier'],
                company=company
            )

        try:
            ledger_entry = record_stock_movement(
                company=company,
                product=product,
                warehouse=warehouse,
                transaction_type='SALE_OUT',
                quantity=data['quantity'],
                direction='OUT',
                unit_cost=data['unit_cost'],
                supplier=None,
                reference=data.get('reference', ''),
                notes=data.get('notes', '')
            )

        except ValueError as error:
            return Response(
                {'error': str(error)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                'message': 'Sale recorded successfully!',
                'transaction_id': ledger_entry.id,
                'product': product.name,
                'warehouse': warehouse.name,
                'quantity_sold': ledger_entry.quantity
            },
            status=status.HTTP_201_CREATED
        )
class StockAdjustmentView(APIView):

    permission_classes = [IsAdminOrManagerForWrite]

    def post(self, request):

        serializer = StockMovementSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        company = request.user.profile.company
        data = serializer.validated_data

        product = get_object_or_404(
            Product,
            id=data['product'],
            company=company
        )

        warehouse = get_object_or_404(
            Warehouse,
            id=data['warehouse'],
            company=company
        )

        try:
            ledger_entry = record_stock_movement(
                company=company,
                product=product,
                warehouse=warehouse,
                transaction_type='ADJUSTMENT',
                quantity=data['quantity'],
                direction=data.get('direction', 'OUT'),
                unit_cost=data['unit_cost'],
                reference=data.get('reference', ''),
                notes=data.get('notes', '')
            )

        except ValueError as error:
            return Response(
                {'error': str(error)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                'message': 'Stock adjustment recorded successfully!',
                'transaction_id': ledger_entry.id,
                'product': product.name,
                'warehouse': warehouse.name,
                'quantity_adjusted': ledger_entry.quantity,
                'direction': ledger_entry.direction
            },
            status=status.HTTP_201_CREATED
        )    
from .services import transfer_stock


class StockTransferView(APIView):

    permission_classes = [IsAdminOrManagerForWrite]

    def post(self, request):

        serializer = StockTransferSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        company = request.user.profile.company
        data = serializer.validated_data

        source_warehouse = get_object_or_404(
            Warehouse,
            id=data['warehouse'],
            company=company
        )

        destination_warehouse = get_object_or_404(
            Warehouse,
            id=data['destination_warehouse'],
            company=company
        )

        product = get_object_or_404(
            Product,
            id=data['product'],
            company=company
        )

        try:
            entries = transfer_stock(
                company=company,
                product=product,
                source_warehouse=source_warehouse,
                destination_warehouse=destination_warehouse,
                quantity=data['quantity'],
                reference=data.get('reference', ''),
                notes=data.get('notes', '')
            )

        except ValueError as error:
            return Response(
                {'error': str(error)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                'message': 'Stock transferred successfully!',
                'source_transaction_id': entries[0].id,
                'destination_transaction_id': entries[1].id,
                'product': product.name,
                'quantity_transferred': data['quantity'],
                'source_warehouse': source_warehouse.name,
                'destination_warehouse': destination_warehouse.name
            },
            status=status.HTTP_201_CREATED
        )   
class StockReturnView(APIView):

    permission_classes = [IsAdminOrManagerForWrite]

    def post(self, request):

        serializer = StockReturnSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        company = request.user.profile.company
        data = serializer.validated_data

        product = get_object_or_404(
            Product,
            id=data['product'],
            company=company
        )

        warehouse = get_object_or_404(
            Warehouse,
            id=data['warehouse'],
            company=company
        )

        try:
            ledger_entry = record_stock_movement(
                company=company,
                product=product,
                warehouse=warehouse,
                transaction_type='RETURN',
                quantity=data['quantity'],
                direction='IN',
                unit_cost=data['unit_cost'],
                reference=data.get('reference', ''),
                notes=data.get('notes', '')
            )

        except ValueError as error:
            return Response(
                {'error': str(error)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                'message': 'Stock return recorded successfully!',
                'transaction_id': ledger_entry.id,
                'product': product.name,
                'warehouse': warehouse.name,
                'quantity_returned': ledger_entry.quantity,
                'direction': ledger_entry.direction
            },
            status=status.HTTP_201_CREATED
        )
class LowStockView(APIView):

    permission_classes = [IsCompanyStaff]

    def get(self, request):

        company = request.user.profile.company

        products = Product.objects.filter(
            company=company,
            is_active=True
        )

        low_stock_products = []

        for product in products:

            total_stock = StockLevel.objects.filter(
                company=company,
                product=product
            ).aggregate(
                total=Sum('quantity_on_hand')
            )['total'] or 0

            if total_stock <= product.low_stock_threshold:

                low_stock_products.append({
                    'product_id': product.id,
                    'product_name': product.name,
                    'sku': product.sku,
                    'total_stock': total_stock,
                    'low_stock_threshold': product.low_stock_threshold,
                    'status': 'LOW STOCK'
                })

        return Response(
            {
                'count': len(low_stock_products),
                'low_stock_products': low_stock_products
            },
            status=status.HTTP_200_OK
        )
class StockLevelView(APIView):

    permission_classes = [IsCompanyStaff]

    def get(self, request):

        company = request.user.profile.company

        stock_levels = StockLevel.objects.filter(
            company=company
        ).select_related(
            'product',
            'warehouse'
        )

        data = []

        for stock in stock_levels:
            data.append({
                'id': stock.id,
                'product_id': stock.product.id,
                'product_name': stock.product.name,
                'sku': stock.product.sku,
                'warehouse_id': stock.warehouse.id,
                'warehouse_name': stock.warehouse.name,
                'quantity_on_hand': stock.quantity_on_hand,
            })

        return Response(data, status=status.HTTP_200_OK)