from django.contrib.auth import authenticate, login as auth_login
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect, ensure_csrf_cookie
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Profile
from .serializers import LoginSerializer, ProfileSerializer, UserSerializer


@api_view(['GET'])
def first_view(request):
    return JsonResponse({'message': 'Welcome to Django class'})


@api_view(['GET'])
def second_view(request, id):
    return JsonResponse({'message': 'Hello World from second view', 'id': id})


@ensure_csrf_cookie
@api_view(['GET'])
def greeting(request):
    return JsonResponse({'greetings': 'Welcome to Django Class'})


@method_decorator(csrf_protect, name='dispatch')
class LoginView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        credentials = serializer.validated_data
        assert isinstance(credentials, dict)
        user = authenticate(
            request._request, username=credentials['username'], password=credentials['password']
        )
        if user is None:
            return Response({'message': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        auth_login(request._request, user)
        return Response({'message': 'Login successful'})


class UserCreate(generics.CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = UserSerializer


class ProfileCreate(generics.CreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ProfileSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        profile, created = Profile.objects.get_or_create(
            user=request.user, defaults=serializer.validated_data
        )
        if not created:
            return Response({'detail': 'A profile already exists.'}, status=status.HTTP_409_CONFLICT)
        return Response(self.get_serializer(profile).data, status=status.HTTP_201_CREATED)
