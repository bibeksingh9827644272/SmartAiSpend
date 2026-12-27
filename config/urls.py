from django.contrib import admin
from django.urls import include, path
from finance import views
urlpatterns = [path('', views.home), path('admin/', admin.site.urls), path('api/', include('finance.urls')), path('health/', views.health)]
