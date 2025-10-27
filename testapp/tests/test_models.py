from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculator = Calculator.objects.create()
        self.assertIsInstance(calculator, Calculator)
        self.assertEqual(calculator.result, 0.0)
        
    def test_model_methods(self):
        calculator = Calculator.objects.create()
        
        self.assertEqual(calculator.add(5, 3), 8)
        
        self.assertEqual(calculator.subtract(5, 3), 2)
        
        self.assertEqual(calculator.multiply(5, 3), 15)
        
        self.assertEqual(calculator.divide(6, 3), 2)
        
        with self.assertRaises(ValueError) as context:
            calculator.divide(5, 0)
        self.assertTrue("Cannot divide by zero." in str(context.exception))
        
        self.assertEqual(calculator.get_result(), 0.0)
        
        calculator.result = 10.0
        self.assertEqual(calculator.clear(), 0.0)
        self.assertEqual(calculator.result, 0.0)