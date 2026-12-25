
from rest_framework import serializers
from .models import Supplier


class SupplierSerializer(serializers.ModelSerializer):

    class Meta:
        model = Supplier

        fields = [
            'id',
            'company',
            'name',
            'email',
            'phone',
            'address',
            'contact_person',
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
