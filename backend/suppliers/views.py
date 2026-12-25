
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Supplier
from .serializers import SupplierSerializer
from accounts.permissions import IsAdminOrManagerForWrite


class SupplierViewSet(viewsets.ModelViewSet):

    serializer_class = SupplierSerializer
    permission_classes = [IsAdminOrManagerForWrite]

    def get_queryset(self):
        company = self.request.user.profile.company

        return Supplier.objects.filter(
            company=company
        ).order_by('-created_at')

    def perform_create(self, serializer):
        company = self.request.user.profile.company

        serializer.save(company=company)

