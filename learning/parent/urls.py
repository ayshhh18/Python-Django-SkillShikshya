from django.urls import path

from .views import ParentDetail, ParentList

urlpatterns = [
    path('', ParentList.as_view(), name='parent_list'),
    path('all/', ParentList.as_view(http_method_names=['get', 'head', 'options'])),
    path('create/', ParentList.as_view(http_method_names=['post', 'options'])),
    path('<int:pk>/', ParentDetail.as_view(), name='parent_detail'),
    path('update/<int:pk>/', ParentDetail.as_view(http_method_names=['put', 'patch', 'options'])),
    path('delete/<int:pk>/', ParentDetail.as_view(http_method_names=['delete', 'options'])),
]
