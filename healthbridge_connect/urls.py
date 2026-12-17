"""healthbridge_connect URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""

from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponseRedirect


def home(request):
    """Redirect root URL to symptom input page."""
    return HttpResponseRedirect('/symptoms/')


urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('users/', include('users.urls', namespace='users')),
    path('symptoms/', include('symptoms.urls', namespace='symptoms')),
    path('assessment/', include('assessment.urls', namespace='assessment')),
    path('consultation/', include('consultation.urls', namespace='consultation')),
    path('provider/', include('provider_dashboard.urls', namespace='provider_dashboard')),
]