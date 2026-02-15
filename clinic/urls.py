from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('doctors/', views.doctors_list),
    path('services/', views.services_list),
    path('appointments/', views.appointments_list),
]