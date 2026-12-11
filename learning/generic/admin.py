from django.contrib import admin

from .models import Customer, Doctor, Order, Patient

admin.site.register([Customer, Order, Doctor, Patient])
