from django.urls import path

from .views import TeachingDetail, TeachingList

urlpatterns = [
    path('', TeachingList.as_view(), name='teaching_list'),
    path('retrive/', TeachingList.as_view(http_method_names=['get', 'head', 'options'])),
    path('create/', TeachingList.as_view(http_method_names=['post', 'options'])),
    path('<int:pk>/', TeachingDetail.as_view(), name='teaching_detail'),
    path('update/<int:pk>/', TeachingDetail.as_view(http_method_names=['put', 'patch', 'options'])),
    path('delete/<int:pk>/', TeachingDetail.as_view(http_method_names=['delete', 'options'])),
]
