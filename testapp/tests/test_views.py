from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator
import json  # Import json module

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create(result=0.0)  # Create a default calculator instance

    def test_get_endpoint(self):
        url = reverse('calculate')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)  # Assert initial result is 0.0
        
        Calculator.objects.all().delete()  # Delete all existing Calculator objects
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)  # Should still return 200 OK
        self.assertEqual(response.data['result'], 0.0)  # And create a new Calculator object with result 0.0

    def test_post_endpoint_add(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 5.0, 'num2': 3.5}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.5)
        
    def test_post_endpoint_subtract(self):
        url = reverse('calculate')
        data = {'operation': 'subtract', 'num1': 10.5, 'num2': 3.2}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 7.3)
        
    def test_post_endpoint_multiply(self):
        url = reverse('calculate')
        data = {'operation': 'multiply', 'num1': 5.5, 'num2': 2.0}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 11.0)
        
    def test_post_endpoint_divide(self):
        url = reverse('calculate')
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.5}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 4.0)
        
    def test_post_endpoint_divide_by_zero(self):
        url = reverse('calculate')
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Cannot divide by zero.", str(response.data['error']))
        
    def test_post_endpoint_clear(self):
        url = reverse('calculate')
        calculator = Calculator.objects.first()
        calculator.result = 15.0
        calculator.save()
        data = {'operation': 'clear'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)  # Assert that it clears

    def test_post_endpoint_invalid_operation(self):
        url = reverse('calculate')
        data = {'operation': 'invalid', 'num1': 5.0, 'num2': 3.5}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid operation", str(response.data['error']))
        
    def test_post_endpoint_missing_parameters(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 5.0}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Missing parameters", str(response.data['error']))

    def test_post_endpoint_invalid_number_format(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 'abc', 'num2': 3.5}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", str(response.data['error']))