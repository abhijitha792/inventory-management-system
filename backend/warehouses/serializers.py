
from rest_framework import serializers
from .models import Warehouse


class WarehouseSerializer(serializers.ModelSerializer):

    class Meta:
        model = Warehouse

        fields = [
            'id',
            'company',
            'name',
            'code',
            'address',
            'is_active',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'company',
            'created_at',
            'updated_at',
        ]

    def validate_code(self, value):
        company = self.context['request'].user.profile.company

        warehouses = Warehouse.objects.filter(
            company=company,
            code=value
        )

        if self.instance:
            warehouses = warehouses.exclude(
                pk=self.instance.pk
            )

        if warehouses.exists():
            raise serializers.ValidationError(
                "This warehouse code already exists in your company."
            )

        return value
