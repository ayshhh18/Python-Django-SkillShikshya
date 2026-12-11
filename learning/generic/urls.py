from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views
router = DefaultRouter()
router.root_view_name = "generic-api-root"
router.register("customers", views.CustomerViewSet, basename="customer")

urlpatterns = [
    path("", include(router.urls)),
    path('orders/', views.CreateGetOrderView.as_view(), name='create_get_order'),
    path('orders/<int:pk>/', views.OrderDetailView.as_view(), name='get_order_detail'),
    path('doctors/', views.CreateGetDoctorView.as_view(), name='get_create_doctor'),
    path('patients/', views.CreateGetPatientView.as_view(), name='get_create_patient'),
    path("books/", views.BookListCreateView.as_view(), name="book-list"),
    path("books/<int:pk>/", views.BookDetailView.as_view(), name="book-detail"),
    path("books/page/", views.BookBrowseView.as_view(), name="book-page-list"),
    path("books/limit/", views.BookLimitListView.as_view(), name="book-limit-list"),
    path("books/genre/function/", views.book_genre_list, name="book-genre-function"),
    path("books/genre/class/", views.BookGenreListView.as_view(), name="book-genre-class"),
    path("books/cursor/", views.BookCursorListView.as_view(), name="book-cursor-list"),
]
