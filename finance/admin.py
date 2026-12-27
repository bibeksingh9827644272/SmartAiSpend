from django.contrib import admin
from .models import User, Profile, Transaction, Budget, SavingsGoal, RecurringExpense
for model in (User,Profile,Transaction,Budget,SavingsGoal,RecurringExpense): admin.site.register(model)
