
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Warehouse
from .serializers import WarehouseSerializer
from accounts.permissions import IsAdminOrManagerForWrite


class WarehouseViewSet(viewsets.ModelViewSet):

    serializer_class = WarehouseSerializer
    permission_classes = [IsAdminOrManagerForWrite]

    def get_queryset(self):
        company = self.request.user.profile.company

        return Warehouse.objects.filter(
            company=company
        ).order_by('-created_at')

    def perform_create(self, serializer):
        company = self.request.user.profile.company

        serializer.save(company=company)

