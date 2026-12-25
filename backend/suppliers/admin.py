
from django.contrib import admin
from .models import Supplier


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'phone',
        'company',
        'is_active',
    )

    search_fields = (
        'name',
        'email',
        'phone',
    )

    list_filter = (
        'company',
        'is_active',
    )

