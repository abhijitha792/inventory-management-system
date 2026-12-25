
from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient

from companies.models import Company
from accounts.models import UserProfile
from warehouses.models import Warehouse


class WarehouseTenantTests(APITestCase):

    def setUp(self):
        self.company1 = Company.objects.create(
            name="Green Mart",
            email="green-warehouse@example.com"
        )

        self.company2 = Company.objects.create(
            name="Bright Stores",
            email="bright-warehouse@example.com"
        )

        self.user = User.objects.create_user(
            username="warehouse_staff",
            password="TestPassword@123"
        )

        UserProfile.objects.create(
            user=self.user,
            company=self.company1,
            role="STAFF"
        )

        Warehouse.objects.create(
            company=self.company1,
            name="Green Main",
            code="GW001"
        )

        Warehouse.objects.create(
            company=self.company2,
            name="Bright Main",
            code="BW001"
        )

        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_staff_can_view_own_warehouses(self):
        response = self.client.get("/api/v1/warehouses/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "Green Main")

    def test_staff_cannot_view_other_company_warehouses(self):
        response = self.client.get("/api/v1/warehouses/")

        names = [item["name"] for item in response.data]

        self.assertNotIn("Bright Main", names)

    def test_staff_cannot_create_warehouse(self):
        data = {
            "name": "Staff Warehouse",
            "code": "GW002"
        }

        response = self.client.post(
            "/api/v1/warehouses/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, 403)

