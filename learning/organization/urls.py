from django.urls import path
from . import views

urlpatterns = [
    path("organizations/", views.OrganizationList.as_view(), name="organization_list"),
    path("organizations/search/", views.organization_search, name="organization_search"),
    path("organizations/count/", views.organization_count, name="organization_count"),
    path("organizations/latest/", views.organization_latest, name="organization_latest"),
    path("organizations/today/", views.organization_today, name="organization_today"),
    path("organizations/<int:pk>/", views.OrganizationDetail.as_view(), name="organization_detail"),
    path("courses/", views.CourseList.as_view(), name="course_list"),
    path("courses/<int:pk>/", views.CourseDetail.as_view(), name="course_detail"),
    path("instructors/", views.InstructorList.as_view(), name="instructor_list"),
    path("instructors/<int:pk>/", views.InstructorDetail.as_view(), name="instructor_detail"),
]
