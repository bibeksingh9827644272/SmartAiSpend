import csv, io
from decimal import Decimal
from django.contrib.auth import login, logout
from django.db.models import Sum
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from .models import User, Profile, Transaction, Budget, SavingsGoal, RecurringExpense
from .serializers import UserSerializer, RegisterSerializer, LoginSerializer, ProfileSerializer, TransactionSerializer, BudgetSerializer, SavingsGoalSerializer, RecurringExpenseSerializer
class OwnedViewSet(viewsets.ModelViewSet):
    permission_classes=[IsAuthenticated]
    def get_queryset(self): return self.serializer_class.Meta.model.objects.filter(user=self.request.user)
class TransactionViewSet(OwnedViewSet): serializer_class=TransactionSerializer
class BudgetViewSet(OwnedViewSet): serializer_class=BudgetSerializer
class SavingsGoalViewSet(OwnedViewSet): serializer_class=SavingsGoalSerializer
class RecurringExpenseViewSet(OwnedViewSet): serializer_class=RecurringExpenseSerializer
@api_view(['GET'])
@permission_classes([AllowAny])
def home(request):
    return JsonResponse({
        'name': 'AI Personal Finance Assistant',
        'service': 'Django + PostgreSQL API',
        'status': 'ok',
        'endpoints': {'health': '/health/', 'api': '/api/', 'admin': '/admin/'},
    })
@api_view(['GET'])
@permission_classes([AllowAny])
def health(request): return JsonResponse({'status':'ok','service':'spendsmart-django'})
@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    s=RegisterSerializer(data=request.data); s.is_valid(raise_exception=True); user=s.save(); login(request,user); return Response({'user':UserSerializer(user).data},status=201)
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    s=LoginSerializer(data=request.data); s.is_valid(raise_exception=True); login(request,s.validated_data['user']); return Response({'user':UserSerializer(s.validated_data['user']).data})
@api_view(['POST'])
def logout_view(request): logout(request); return Response({'detail':'Logged out.'})
@api_view(['GET','PATCH'])
def profile(request):
    p, _=Profile.objects.get_or_create(user=request.user)
    if request.method=='PATCH': s=ProfileSerializer(p,data=request.data,partial=True); s.is_valid(raise_exception=True); s.save()
    else: s=ProfileSerializer(p)
    return Response({'user':UserSerializer(request.user).data,'profile':s.data})
@api_view(['GET'])
def dashboard(request):
    qs=Transaction.objects.filter(user=request.user); income=qs.filter(type='income').aggregate(v=Sum('amount'))['v'] or Decimal('0'); expense=qs.filter(type='expense').aggregate(v=Sum('amount'))['v'] or Decimal('0')
    return Response({'income':income,'expenses':expense,'balance':income-expense,'transaction_count':qs.count(),'currency':getattr(getattr(request.user,'profile',None),'currency','USD')})
@api_view(['GET'])
def export_csv(request):
    response=HttpResponse(content_type='text/csv'); response['Content-Disposition']='attachment; filename="transactions.csv"'; w=csv.writer(response); w.writerow(['date','type','category','description','amount'])
    for t in Transaction.objects.filter(user=request.user).order_by('date'): w.writerow([t.date,t.type,t.category,t.description,t.amount])
    return response
@api_view(['POST'])
def calculator(request):
    p=request.data; principal=Decimal(str(p.get('principal',0))); rate=Decimal(str(p.get('rate',0)))/100; years=Decimal(str(p.get('years',0))); n=Decimal(str(p.get('periods_per_year',12))); kind=p.get('kind','compound')
    if kind=='simple': total=principal*(1+rate*years)
    else: total=principal*((1+rate/n)**(n*years)) if n else principal
    return Response({'principal':principal,'total':total,'interest':total-principal,'kind':kind})
@api_view(['POST'])
def assistant(request):
    msg=str(request.data.get('message','')).strip(); return Response({'reply':"I’m the SpendSmart assistant stub. For now, I can help you plan a budget, review spending categories, or explain savings concepts. An LLM provider can replace this safe response.",'received':msg,'provider':'stub'})
