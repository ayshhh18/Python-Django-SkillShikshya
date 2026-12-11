from django.contrib.auth.models import User
from rest_framework.permissions import SAFE_METHODS, BasePermission, IsAuthenticated


def is_lesson_admin(user):
    return isinstance(user, User) and (user.is_superuser or user.groups.filter(name='admin').exists())


def is_lesson_doctor(user):
    return isinstance(user, User) and user.groups.filter(name='doctor').exists()


class DoctorDirectoryPermission(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return IsAuthenticated().has_permission(request, view)
        return is_lesson_admin(request.user)
