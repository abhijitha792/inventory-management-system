from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient

from companies.models import Company
from accounts.models import UserProfile
from suppliers.models import Supplier


class SupplierTenantTests(APITestCase):

    def setUp(self):
        self.company1 = Company.objects.create(
            name="Green Mart",
            email="green-supplier@example.com"
        )

        self.company2 = Company.objects.create(
            name="Bright Stores",
            email="bright-supplier@example.com"
        )

        self.user = User.objects.create_user(
            username="supplier_staff",
            password="TestPassword@123"
        )

        UserProfile.objects.create(
            user=self.user,
            company=self.company1,
            role="STAFF"
        )

        Supplier.objects.create(
            company=self.company1,
            name="Green Supplier"
        )

        Supplier.objects.create(
            company=self.company2,
            name="Bright Supplier"
        )

        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_staff_can_view_own_suppliers(self):
        response = self.client.get("/api/v1/suppliers/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "Green Supplier")

    def test_staff_cannot_view_other_company_suppliers(self):
        response = self.client.get("/api/v1/suppliers/")

        names = [item["name"] for item in response.data]

        self.assertNotIn("Bright Supplier", names)

    def test_staff_cannot_create_supplier(self):
        data = {
            "name": "Staff Supplier"
        }

        response = self.client.post(
            "/api/v1/suppliers/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, 403)
