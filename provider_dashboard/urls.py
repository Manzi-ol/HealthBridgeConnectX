"""provider_dashboard URL Configuration"""

from django.urls import path
from . import views

app_name = 'provider_dashboard'

urlpatterns = [
    path('', views.provider_dashboard, name='dashboard'),
    path('accept/<int:consultation_id>/', views.accept_consultation, name='accept'),
    path('reject/<int:consultation_id>/', views.reject_consultation, name='reject'),
]