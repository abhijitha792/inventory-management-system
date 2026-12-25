from django.contrib import admin
from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone', 'allow_negative_stock', 'created_at')
    search_fields = ('name', 'email')
    list_filter = ('allow_negative_stock',)

# Register your models here.
