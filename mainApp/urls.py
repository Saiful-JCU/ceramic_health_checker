from django.url import path
from mainApp.views import home

urlpatterns = [
    path('', home),
]