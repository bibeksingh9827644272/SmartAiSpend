from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings
class User(AbstractUser):
    email=models.EmailField(unique=True)
    mobile=models.CharField(max_length=30, blank=True, unique=True, null=True)
class Profile(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='profile')
    currency=models.CharField(max_length=8,default='USD'); language=models.CharField(max_length=12,default='en')
    monthly_income=models.DecimalField(max_digits=12,decimal_places=2,default=0); timezone=models.CharField(max_length=64,default='UTC')
class Transaction(models.Model):
    TYPE_CHOICES=[('income','Income'),('expense','Expense')]
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='transactions')
    amount=models.DecimalField(max_digits=12,decimal_places=2); type=models.CharField(max_length=10,choices=TYPE_CHOICES)
    category=models.CharField(max_length=80); description=models.CharField(max_length=255,blank=True); date=models.DateField()
    created_at=models.DateTimeField(auto_now_add=True)
class Budget(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='budgets'); category=models.CharField(max_length=80)
    amount=models.DecimalField(max_digits=12,decimal_places=2); period=models.CharField(max_length=20,default='monthly'); start_date=models.DateField()
class SavingsGoal(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='savings_goals'); name=models.CharField(max_length=120)
    target_amount=models.DecimalField(max_digits=12,decimal_places=2); current_amount=models.DecimalField(max_digits=12,decimal_places=2,default=0); target_date=models.DateField(null=True,blank=True)
class RecurringExpense(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='recurring_expenses'); name=models.CharField(max_length=120)
    amount=models.DecimalField(max_digits=12,decimal_places=2); category=models.CharField(max_length=80); frequency=models.CharField(max_length=20,default='monthly'); next_due=models.DateField(); active=models.BooleanField(default=True)
