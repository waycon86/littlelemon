from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import MenuItem

class MenuTests(APITestCase):
    def test_menu_list_public(self):
        MenuItem.objects.create(title="Pasta", price="12.50", inventory=10)
        resp = self.client.get("/api/menu/")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(resp.json()), 1)

class BookingTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user("tester", "t@t.com", "pass12345")

    def _jwt_token(self):
        r = self.client.post("/api/auth/jwt/create/", {"username":"tester","password":"pass12345"})
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        return r.json()["access"]

    def test_booking_requires_auth(self):
        r = self.client.get("/api/bookings/")
        self.assertEqual(r.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_booking_with_jwt(self):
        token = self._jwt_token()
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
        data = {"name":"Alice","no_of_guests":2,"booking_date":"2030-01-01T19:00:00Z"}
        r = self.client.post("/api/bookings/", data, format="json")
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
