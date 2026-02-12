from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_order, name='create-order'),
    path('<int:order_id>/complete/', views.complete_order, name='complete-order'),
]
