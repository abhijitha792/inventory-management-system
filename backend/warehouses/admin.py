
from django.contrib import admin
from .models import Warehouse


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'code',
        'company',
        'address',
        'is_active',
    )

    search_fields = ('name', 'code')
    list_filter = ('company', 'is_active')

