from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.menu_list, name='menu-list'),
]
