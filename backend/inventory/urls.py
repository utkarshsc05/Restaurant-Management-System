from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.inventory_list, name='inventory-list'),
]
