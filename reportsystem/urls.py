from django.urls import path

from .views import generate_report, report_home

app_name = 'reportsystem'

urlpatterns = [
    path('', report_home, name='home'),
    path('generate/', generate_report, name='generate'),
]
