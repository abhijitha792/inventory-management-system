from django.db import models
from companies.models import Company


class Product(models.Model):

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='products'
    )

    name = models.CharField(max_length=255)

    sku = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    category = models.CharField(max_length=100, blank=True)

    unit = models.CharField(max_length=50, default='pcs')

    selling_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    cost_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    low_stock_threshold = models.PositiveIntegerField(default=10)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['company', 'sku'],
                name='unique_sku_per_company'
            )
        ]

    def __str__(self):
        return f"{self.name} ({self.sku})"

# Create your models here.
