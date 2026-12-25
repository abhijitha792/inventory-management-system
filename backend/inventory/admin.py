
from django.contrib import admin
from .models import StockLedger
from .models import StockLevel


@admin.register(StockLedger)
class StockLedgerAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'company',
        'product',
        'warehouse',
        'transaction_type',
        'quantity',
        'unit_cost',
        'created_at',
    )

    search_fields = (
        'product__name',
        'reference',
    )

    list_filter = (
        'company',
        'transaction_type',
        'warehouse',
    )

    readonly_fields = (
        'company',
        'product',
        'warehouse',
        'supplier',
        'transaction_type',
        'quantity',
        'direction',
        'unit_cost',
        'reference',
        'notes',
        'created_at',
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
@admin.register(StockLevel)
class StockLevelAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'company',
        'product',
        'warehouse',
        'quantity_on_hand',
        'updated_at',
    )

    search_fields = (
        'product__name',
        'warehouse__name',
    )

    list_filter = (
        'company',
        'warehouse',
    )

    readonly_fields = (
        'company',
        'product',
        'warehouse',
        'quantity_on_hand',
        'updated_at',
    )
