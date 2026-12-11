from rest_framework import filters, generics, viewsets
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle

from .models import Author, Genre, Record
from .permissions import IsOwnerOrReadOnly
from .serializers import AuthorListSerializer, AuthorSerializer, GenreSerializer, RecordSerializer


class AuthorRateThrottle(UserRateThrottle):
    scope = 'authors'
    rate = '100/hour'


class AuthorPagination(PageNumberPagination):
    page_size = 10


class AuthorViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    throttle_classes = [AuthorRateThrottle]
    queryset = Author.objects.select_related('created_by').order_by('pk')
    pagination_class = AuthorPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']

    def get_serializer_class(self):
        if self.action == 'list':
            return AuthorListSerializer
        return AuthorSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=['post'])
    def feature(self, request, pk=None):
        author = self.get_object()
        author.featured = True
        author.save(update_fields=['featured'])
        return Response(self.get_serializer(author).data)

    def handle_exception(self, exc):
        # Keep the error format used in the previous Author lesson.
        response = super().handle_exception(exc)
        response.data = {'errors': response.data}
        return response


class MyAuthorList(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = AuthorListSerializer
    pagination_class = AuthorPagination

    def get_queryset(self):
        return Author.objects.filter(created_by=self.request.user).order_by('pk')


class GenreViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [AllowAny]
    queryset = Genre.objects.order_by('name', 'pk')
    serializer_class = GenreSerializer


class CreateGetRecordView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Record.objects.order_by('pk')
    serializer_class = RecordSerializer


class RecordDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Record.objects.all()
    serializer_class = RecordSerializer
