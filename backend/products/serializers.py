
from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product

        fields = [
            'id',
            'company',
            'name',
            'sku',
            'description',
            'category',
            'unit',
            'selling_price',
            'cost_price',
            'low_stock_threshold',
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

    def validate_sku(self, value):
        company = self.context['request'].user.profile.company

        products = Product.objects.filter(
            company=company,
            sku=value
        )

        if self.instance:
            products = products.exclude(pk=self.instance.pk)

        if products.exists():
            raise serializers.ValidationError(
                "A product with this SKU already exists in your company."
            )

        return value

