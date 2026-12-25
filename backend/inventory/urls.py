from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    StockLedgerViewSet,
    PurchaseInView,
    SaleOutView,
    StockAdjustmentView,
    StockTransferView,
    StockReturnView,
    LowStockView,
    StockLevelView

)

router = DefaultRouter()

router.register(
    'stock-transactions',
    StockLedgerViewSet,
    basename='stock-transaction'
)

urlpatterns = [
    path(
        'stock/purchase/',
        PurchaseInView.as_view(),
        name='stock-purchase'
    ),
    path('', include(router.urls)),
    path(
    'stock/sale/',
    SaleOutView.as_view(),
    name='stock-sale'
),
path(
    'stock/adjustment/',
    StockAdjustmentView.as_view(),
    name='stock-adjustment'
),
path('stock/transfer/', StockTransferView.as_view(), name='stock-transfer'),
path('stock/return/', StockReturnView.as_view(), name='stock-return'),
path('stock/low-stock/', LowStockView.as_view(), name='low-stock'),
path('stock/levels/', StockLevelView.as_view(), name='stock-levels'),
]