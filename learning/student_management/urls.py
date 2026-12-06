from django.urls import path
from . import views

app_name = "student_management"

urlpatterns = [
    path("students/", views.student_list, name="student-list"),
    path("students/average-age/", views.average_student_age, name="average-age"),
    path("students/<int:pk>/", views.student_detail, name="student-detail"),
    path("students/<int:pk>/courses/", views.student_courses, name="student-courses"),
    path("departments/student-counts/", views.department_student_counts, name="department-counts"),
]
