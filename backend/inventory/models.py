
from django.db import models
from companies.models import Company
from products.models import Product
from warehouses.models import Warehouse
from suppliers.models import Supplier


class StockLedger(models.Model):

    TRANSACTION_TYPES = [
        ('PURCHASE_IN', 'Purchase In'),
        ('SALE_OUT', 'Sale Out'),
        ('TRANSFER', 'Transfer'),
        ('ADJUSTMENT', 'Adjustment'),
        ('RETURN', 'Return'),
    ]

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='stock_transactions'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='stock_transactions'
    )

    warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.PROTECT,
        related_name='stock_transactions'
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='stock_transactions'
    )

    transaction_type = models.CharField(
        max_length=20,
        choices=TRANSACTION_TYPES
    )

    quantity = models.PositiveIntegerField()
    direction = models.CharField(
    max_length=3,
    choices=[
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
    ]
)

    unit_cost = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    reference = models.CharField(
        max_length=100,
        blank=True
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)




    def __str__(self):
        return f"{self.product.name} - {self.transaction_type}"

class StockLevel(models.Model):

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='stock_levels'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='stock_levels'
    )

    warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.CASCADE,
        related_name='stock_levels'
    )

    quantity_on_hand = models.IntegerField(default=0)

    updated_at = models.DateTimeField(auto_now=True)

    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['company', 'product', 'warehouse'],
                name='unique_stock_level_per_warehouse'
            )
        ]

        models.CheckConstraint(
                condition=models.Q(quantity_on_hand__gte=0),
                name='stock_level_non_negative'
            )
        

    def __str__(self):
        return f"{self.product.name} - {self.warehouse.name}: {self.quantity_on_hand}"


