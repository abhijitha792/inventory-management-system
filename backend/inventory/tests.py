
from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient

from companies.models import Company
from accounts.models import UserProfile
from products.models import Product
from warehouses.models import Warehouse
from inventory.models import StockLevel


class InventoryTests(APITestCase):

    def setUp(self):
        self.company = Company.objects.create(
            name="Green Mart",
            email="green-inventory@example.com"
        )

        self.user = User.objects.create_user(
            username="inventory_admin",
            password="TestPassword@123"
        )

        UserProfile.objects.create(
            user=self.user,
            company=self.company,
            role="ADMIN"
        )

        self.product = Product.objects.create(
            company=self.company,
            name="Test Laptop",
            sku="LAP001",
            selling_price=60000,
            cost_price=50000
        )

        self.warehouse = Warehouse.objects.create(
            company=self.company,
            name="Main Warehouse",
            code="MAIN01"
        )

        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_purchase_increases_stock(self):
        response = self.client.post(
            "/api/v1/stock/purchase/",
            {
                "product": self.product.id,
                "warehouse": self.warehouse.id,
                "quantity": 10,
                "unit_cost": "500"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 201)

        stock = StockLevel.objects.get(
            product=self.product,
            warehouse=self.warehouse
        )

        self.assertEqual(stock.quantity_on_hand, 10)

    
    def test_sale_decreases_stock(self):
        StockLevel.objects.create(
            company=self.company,
            product=self.product,
            warehouse=self.warehouse,
            quantity_on_hand=10
        )

        response = self.client.post(
            "/api/v1/stock/sale/",
            {
                "product": self.product.id,
                "warehouse": self.warehouse.id,
                "quantity": 3,
                "unit_cost": "500"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            201,
            response.data
        )

        stock = StockLevel.objects.get(
            product=self.product,
            warehouse=self.warehouse
        )

        self.assertEqual(stock.quantity_on_hand, 7)

    def test_sale_rejects_insufficient_stock(self):
        StockLevel.objects.create(
            company=self.company,
            product=self.product,
            warehouse=self.warehouse,
            quantity_on_hand=5
        )

        response = self.client.post(
            "/api/v1/stock/sale/",
            {
                "product": self.product.id,
                "warehouse": self.warehouse.id,
                "quantity": 10,
                "unit_cost": "500"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 400)

        stock = StockLevel.objects.get(
            product=self.product,
            warehouse=self.warehouse
        )

        self.assertEqual(stock.quantity_on_hand, 5)

    
    def test_transfer_moves_stock_between_warehouses(self):
        destination = Warehouse.objects.create(
            company=self.company,
            name="Branch Warehouse",
            code="BRANCH01"
        )

        StockLevel.objects.create(
            company=self.company,
            product=self.product,
            warehouse=self.warehouse,
            quantity_on_hand=10
        )

        response = self.client.post(
            "/api/v1/stock/transfer/",
            {
                "product": self.product.id,
                "warehouse": self.warehouse.id,
                "destination_warehouse": destination.id,
                "quantity": 4
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            201,
            response.data
        )

        source_stock = StockLevel.objects.get(
            product=self.product,
            warehouse=self.warehouse
        )

        destination_stock = StockLevel.objects.get(
            product=self.product,
            warehouse=destination
        )

        self.assertEqual(source_stock.quantity_on_hand, 6)
        self.assertEqual(destination_stock.quantity_on_hand, 4)



