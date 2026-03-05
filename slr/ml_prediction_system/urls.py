"""
URL configuration for ml_prediction_system project.
"""
from django.urls import path, include

urlpatterns = [
    path('', include('predictor.urls')),
]
