from django.urls import path
from .views import flow_api

urlpatterns = [
    path('flow/', flow_api),
]