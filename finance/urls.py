from django.urls import include, path
from rest_framework.routers import DefaultRouter
from . import views
router=DefaultRouter(); router.register('transactions',views.TransactionViewSet,basename='transaction'); router.register('budgets',views.BudgetViewSet,basename='budget'); router.register('savings-goals',views.SavingsGoalViewSet,basename='savings-goal'); router.register('recurring-expenses',views.RecurringExpenseViewSet,basename='recurring-expense')
urlpatterns=[path('transactions/export/',views.export_csv),path('',include(router.urls)),path('auth/register/',views.register),path('auth/login/',views.login_view),path('auth/logout/',views.logout_view),path('auth/profile/',views.profile),path('dashboard/',views.dashboard),path('calculators/interest/',views.calculator),path('assistant/',views.assistant),path('chatbot/',views.assistant),path('agent/',views.assistant),path('preferences/',views.profile)]
