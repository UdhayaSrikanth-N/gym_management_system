from django.urls import path
from .views import *

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('attendance/', attendance_view, name='attendance'),
    path('report/', report_view, name='report'),
    path('equipment/', equipment_view, name='equipment'),
    path('trainers/', trainer_view, name='trainers'),
    path('supplements/', offer_view, name='supplements'),
]
