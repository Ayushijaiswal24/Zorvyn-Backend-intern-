from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Transaction

User = get_user_model()


class TransactionModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="test@example.com", name="Test User", password="password")

    def test_transaction_creation(self):
        transaction = Transaction.objects.create(
            user=self.user,
            amount=100.00,
            type=Transaction.TransactionType.INCOME,
            category="Salary",
            date="2023-01-01",
            notes="Monthly salary"
        )
        self.assertEqual(transaction.amount, 100.00)
        self.assertEqual(transaction.type, "INCOME")
        self.assertFalse(transaction.is_deleted)


class TransactionAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="test@example.com", name="Test User", password="password", role=User.Role.ADMIN)
        self.client.force_authenticate(user=self.user)

    def test_create_transaction(self):
        data = {
            "amount": 50.00,
            "type": "EXPENSE",
            "category": "Food",
            "date": "2023-01-01",
            "notes": "Lunch"
        }
        response = self.client.post("/api/transactions/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Transaction.objects.count(), 1)

    def test_soft_delete_transaction(self):
        transaction = Transaction.objects.create(
            user=self.user,
            amount=100.00,
            type=Transaction.TransactionType.INCOME,
            category="Salary",
            date="2023-01-01"
        )
        response = self.client.delete(f"/api/transactions/{transaction.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        transaction.refresh_from_db()
        self.assertTrue(transaction.is_deleted)

    def test_filter_transactions(self):
        Transaction.objects.create(
            user=self.user,
            amount=100.00,
            type=Transaction.TransactionType.INCOME,
            category="Salary",
            date="2023-01-01"
        )
        Transaction.objects.create(
            user=self.user,
            amount=50.00,
            type=Transaction.TransactionType.EXPENSE,
            category="Food",
            date="2023-01-02"
        )
        response = self.client.get("/api/transactions/?type=INCOME")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)