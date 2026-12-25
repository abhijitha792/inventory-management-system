
from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient

from companies.models import Company
from accounts.models import UserProfile
from products.models import Product


class ProductPermissionTests(APITestCase):

    def setUp(self):
        # Create two separate companies
        self.company1 = Company.objects.create(
            name="Green Mart",
            email="green-test@example.com"
        )

        self.company2 = Company.objects.create(
            name="Bright Stores",
            email="bright-test@example.com"
        )

        # Create a Staff user
        self.staff = User.objects.create_user(
            username="teststaff",
            password="TestPassword@123"
        )

        UserProfile.objects.create(
            user=self.staff,
            company=self.company1,
            role="STAFF"
        )

        # Create a Manager user
        self.manager = User.objects.create_user(
            username="testmanager",
            password="TestPassword@123"
        )

        UserProfile.objects.create(
            user=self.manager,
            company=self.company1,
            role="MANAGER"
        )

        # Create a product belonging to Green Mart
        self.product = Product.objects.create(
            company=self.company1,
            name="Test Laptop",
            sku="TEST001",
            selling_price="45000.00",
            cost_price="40000.00"
        )

        # Create a product belonging to Bright Stores
        self.other_product = Product.objects.create(
            company=self.company2,
            name="Other Laptop",
            sku="TEST001",
            selling_price="50000.00",
            cost_price="42000.00"
        )

        self.staff_client = APIClient()
        self.staff_client.force_authenticate(user=self.staff)

        self.manager_client = APIClient()
        self.manager_client.force_authenticate(user=self.manager)

    def test_staff_can_view_own_company_products(self):
        response = self.staff_client.get("/api/v1/products/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "Test Laptop")

    def test_staff_cannot_create_products(self):
        data = {
            "name": "Staff New Product",
            "sku": "STAFF001",
            "selling_price": "1000.00",
            "cost_price": "500.00"
        }

        response = self.staff_client.post(
            "/api/v1/products/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, 403)

    def test_manager_can_create_products(self):
        data = {
            "name": "Manager New Product",
            "sku": "MGR001",
            "selling_price": "2000.00",
            "cost_price": "1500.00"
        }

        response = self.manager_client.post(
            "/api/v1/products/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["company"], self.company1.id)

    def test_staff_cannot_see_other_company_products(self):
        response = self.staff_client.get("/api/v1/products/")

        product_names = [
            product["name"] for product in response.data
        ]

        self.assertIn("Test Laptop", product_names)
        self.assertNotIn("Other Laptop", product_names)

