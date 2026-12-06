from django.contrib import admin
from .models import Organization, Course, Instructor

# Register your models here.
admin.site.register(Organization)
admin.site.register(Course)

admin.site.register(Instructor)
