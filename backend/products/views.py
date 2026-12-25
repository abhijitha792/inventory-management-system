
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Product
from .serializers import ProductSerializer
from accounts.permissions import IsCompanyStaff
from accounts.permissions import IsAdminOrManagerForWrite


class ProductViewSet(viewsets.ModelViewSet):

    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrManagerForWrite]

    def get_queryset(self):
        company = self.request.user.profile.company

        return Product.objects.filter(
            company=company
        ).order_by('-created_at')

    def perform_create(self, serializer):
        company = self.request.user.profile.company

        serializer.save(company=company)

