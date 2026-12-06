from django.urls import path

from . import views

urlpatterns = [
    path('org/', views.OrganizationWithInstructorsList.as_view(), name='create_organization'),
    path('org/<int:pk>/', views.OrganizationWithInstructorsDetail.as_view(), name='organization_detail_view'),
    path('instructor/', views.InstructorList.as_view(), name='create_instructor'),
    path('instructor/<int:pk>/', views.InstructorDetail.as_view(), name='instructor_detail_view'),
]
