from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create(result=10.0)
        
    def test_serializer_valid_data(self):
        serializer_data = {
            'result': 25.0
        }
        serializer = CalculatorSerializer(self.calculator, data=serializer_data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.calculator.refresh_from_db()  # Refresh instance from db
        self.assertEqual(self.calculator.result, 25.0)  # Assert db value is updated
        
    def test_serializer_invalid_data(self):
        serializer_data = {
            'result': 'invalid'
        }
        serializer = CalculatorSerializer(self.calculator, data=serializer_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('result', serializer.errors)