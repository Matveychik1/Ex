from django.urls import path
from . import views

app_name = 'testhub'   # пункт 1

urlpatterns = [
    path('', views.test_list, name='list'),
    path('<int:pk>/', views.test_detail, name='detail'),
]
