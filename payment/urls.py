from django.urls import path
from . import views

urlpatterns = [
    path('payment/<int:order_id>/', views.payment, name='payment'),
    path('payment_success/<int:order_id>/', views.payment_success, name='payment_success'),
]