from django.shortcuts import render
from .models import Doctor, Service, Appointment

def doctors_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctors.html', {'doctors': doctors})

def services_list(request):
    services = Service.objects.all()
    return render(request, 'services.html', {'services': services})

def appointments_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'appointments.html', {'appointments': appointments})

def home(request):
    return render(request, 'home.html')