from django.contrib.auth import authenticate
from rest_framework import serializers
from .models import User, Profile, Transaction, Budget, SavingsGoal, RecurringExpense
class UserSerializer(serializers.ModelSerializer):
    class Meta: model=User; fields=('id','username','email','mobile','first_name','last_name')
class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,min_length=8)
    class Meta: model=User; fields=('username','email','mobile','password','first_name','last_name')
    def create(self, validated_data):
        password=validated_data.pop('password'); user=User(**validated_data); user.set_password(password); user.save(); Profile.objects.create(user=user); return user
class LoginSerializer(serializers.Serializer):
    username=serializers.CharField(); password=serializers.CharField(write_only=True)
    def validate(self,data):
        user=authenticate(username=data['username'],password=data['password'])
        if not user: raise serializers.ValidationError('Invalid credentials.')
        data['user']=user; return data
class ProfileSerializer(serializers.ModelSerializer):
    class Meta: model=Profile; fields=('currency','language','monthly_income','timezone')
class OwnedModelSerializer(serializers.ModelSerializer):
    def create(self,validated_data): return self.Meta.model.objects.create(user=self.context['request'].user,**validated_data)
    class Meta: fields='__all__'
class TransactionSerializer(OwnedModelSerializer):
    class Meta: model=Transaction; fields=('id','amount','type','category','description','date','created_at'); read_only_fields=('id','created_at')
class BudgetSerializer(OwnedModelSerializer):
    class Meta: model=Budget; fields=('id','category','amount','period','start_date'); read_only_fields=('id',)
class SavingsGoalSerializer(OwnedModelSerializer):
    class Meta: model=SavingsGoal; fields=('id','name','target_amount','current_amount','target_date'); read_only_fields=('id',)
class RecurringExpenseSerializer(OwnedModelSerializer):
    class Meta: model=RecurringExpense; fields=('id','name','amount','category','frequency','next_due','active'); read_only_fields=('id',)
