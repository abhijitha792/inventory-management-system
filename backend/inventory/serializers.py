
from rest_framework import serializers
from .models import StockLedger


class StockLedgerSerializer(serializers.ModelSerializer):

    class Meta:
        model = StockLedger

        fields = [
            'id',
            'company',
            'product',
            'warehouse',
            'supplier',
            'transaction_type',
            'quantity',
            'unit_cost',
            'reference',
            'notes',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'company',
            'created_at',
        ]

    def validate(self, data):
        request = self.context['request']
        company = request.user.profile.company

        product = data.get('product')
        warehouse = data.get('warehouse')
        supplier = data.get('supplier')

        if product.company_id != company.id:
            raise serializers.ValidationError(
                "This product does not belong to your company."
            )

        if warehouse.company_id != company.id:
            raise serializers.ValidationError(
                "This warehouse does not belong to your company."
            )

        if supplier and supplier.company_id != company.id:
            raise serializers.ValidationError(
                "This supplier does not belong to your company."
            )

        return data
class StockMovementSerializer(serializers.Serializer):

    product = serializers.IntegerField()
    warehouse = serializers.IntegerField()
    supplier = serializers.IntegerField(required=False, allow_null=True)

    quantity = serializers.IntegerField(min_value=1)
    direction = serializers.ChoiceField(
    choices=['IN', 'OUT'],
    required=False,
    default='OUT'
)

    unit_cost = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        min_value=0
    )

    reference = serializers.CharField(
        max_length=100,
        required=False,
        allow_blank=True
    )

    notes = serializers.CharField(
        required=False,
        allow_blank=True
    )
class StockTransferSerializer(serializers.Serializer):
    product = serializers.IntegerField()
    warehouse = serializers.IntegerField()
    destination_warehouse = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)
    reference = serializers.CharField(
        max_length=100,
        required=False,
        allow_blank=True
    )
    notes = serializers.CharField(
        required=False,
        allow_blank=True
    )
class StockReturnSerializer(serializers.Serializer):

    product = serializers.IntegerField()

    warehouse = serializers.IntegerField()

    quantity = serializers.IntegerField(min_value=1)

    unit_cost = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        min_value=0
    )

    reference = serializers.CharField(
        max_length=100,
        required=False,
        allow_blank=True
    )

    notes = serializers.CharField(
        required=False,
        allow_blank=True
    )