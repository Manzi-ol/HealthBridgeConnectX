"""assessment URL Configuration"""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.assessment_dashboard, name='dashboard'),
    path('run/', views.run_assessment, name='run'),
]