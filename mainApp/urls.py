from django.urls import path
from mainApp.views import home

urlpatterns = [
    path('', home),
]