"""assessment URL Configuration"""

from django.urls import path
from . import views

app_name = 'assessment'

urlpatterns = [
    path('', views.assessment_dashboard, name='dashboard'),
    path('run/', views.run_assessment, name='run'),
]