"""symptoms URL Configuration"""

from django.urls import path
from . import views

app_name = 'symptoms'

urlpatterns = [
    path('', views.index, name='index'),
    path('questionnaire/', views.questionnaire, name='questionnaire'),
    path('results/', views.results, name='results'),
]