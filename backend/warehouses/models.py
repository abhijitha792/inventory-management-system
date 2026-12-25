
from django.db import models
from companies.models import Company


class Warehouse(models.Model):
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='warehouses'
    )

    name = models.CharField(max_length=150)
    code = models.CharField(max_length=50)
    address = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['company', 'code'],
                name='unique_warehouse_code_per_company'
            )
        ]

    def __str__(self):
        return f"{self.name} ({self.code})"

