from django.urls import path

from .lesson_views import StudentEnrollmentDetail, StudentEnrollmentList

urlpatterns = [
    path('std/', StudentEnrollmentList.as_view(), name='student_enrollment_list'),
    path('std/<int:pk>/', StudentEnrollmentDetail.as_view(), name='student_enrollment_detail'),
]
