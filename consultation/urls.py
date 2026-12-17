"""consultation URL Configuration"""

from django.urls import path
from . import views

app_name = 'consultation'

urlpatterns = [
    path('', views.consultation_dashboard, name='dashboard'),
    path('start/', views.start_consultation, name='start'),
    path('message/', views.send_message, name='message'),
]