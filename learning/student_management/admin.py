from django.contrib import admin
from .models import Course, Department, Student

admin.site.register([Course, Department, Student])
