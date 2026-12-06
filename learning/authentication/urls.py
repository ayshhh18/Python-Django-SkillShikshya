from django.urls import path

from . import views

urlpatterns = [
    path('first/', views.first_view, name='firstview'),
    path('first/<int:id>/', views.second_view, name='secondview'),
    path('greeting/', views.greeting, name='greeting'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('createuser/', views.UserCreate.as_view(), name='create_user'),
    path('profile/create/', views.ProfileCreate.as_view(), name='create_profile'),
]
