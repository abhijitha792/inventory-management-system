from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'sku',
        'company',
        'selling_price',
        'cost_price',
        'is_active',
    )

    search_fields = ('name', 'sku')

    list_filter = ('company', 'is_active', 'category')

# Register your models here.
