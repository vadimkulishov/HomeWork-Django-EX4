from django.contrib import admin
from .models import Doctor, Service, Appointment

admin.site.register(Doctor)
admin.site.register(Service)
admin.site.register(Appointment)