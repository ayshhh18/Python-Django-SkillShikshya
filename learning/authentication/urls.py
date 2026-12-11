from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views

urlpatterns = [
    path('jwt/login/', TokenObtainPairView.as_view(), name='jwt_login'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('first/', views.first_view, name='firstview'),
    path('first/<int:id>/', views.second_view, name='secondview'),
    path('greeting/', views.greeting, name='greeting'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('createuser/', views.UserCreate.as_view(), name='create_user'),
    path('profile/create/', views.ProfileCreate.as_view(), name='create_profile'),
]
