from datetime import date
from django.test import TestCase
from rest_framework.test import APIClient
from finance.models import User, Transaction
class ApiTests(TestCase):
    def setUp(self): self.client=APIClient(); self.user=User.objects.create_user(username='test',email='t@example.com',password='password123'); self.client.login(username='test',password='password123')
    def test_health(self): self.client.logout(); self.assertEqual(self.client.get('/health/').status_code,200)
    def test_transaction_and_dashboard(self):
        r=self.client.post('/api/transactions/',{'amount':'10.50','type':'expense','category':'Food','date':str(date.today())},format='json'); self.assertEqual(r.status_code,201); from decimal import Decimal
        self.assertEqual(self.client.get('/api/dashboard/').data['expenses'],Decimal('10.50'))
    def test_export_route(self):
        Transaction.objects.create(user=self.user,amount='2.00',type='expense',category='Test',date=date.today())
        self.assertEqual(self.client.get('/api/transactions/export/').status_code,200)
    def test_calculator(self): self.assertEqual(self.client.post('/api/calculators/interest/',{'principal':100,'rate':10,'years':1,'kind':'simple'},format='json').status_code,200)
