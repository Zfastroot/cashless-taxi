from django.contrib import admin
from .models import Taxi, DriverTaxiAssignment

admin.site.register(Taxi)
admin.site.register(DriverTaxiAssignment)