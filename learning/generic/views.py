from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics, mixins, serializers, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import SAFE_METHODS, IsAuthenticated
from rest_framework.request import Request
from rest_framework.views import APIView

from .filters import BookFilter
from .models import Book, Customer, Doctor, Order, Patient
from .pagination import BookLimitPagination, CustomCursorPagination, CustomPagination, PatientPagination
from .permissions import DoctorDirectoryPermission, is_lesson_admin, is_lesson_doctor
from .serializers import (
    BookSerializer, CreateDoctorSerializer, CreateOrderSerializer, CustomerSerializer,
    GetDoctorSerializer, GetOrderSerializer, PatientSerializer,
)


class CreateGetCustomerView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Customer.objects.order_by('pk')
    serializer_class = CustomerSerializer


class CustomerDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.order_by("pk")
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticated]


class OrderSerializerMixin:
    request: Request

    def get_serializer_class(self):
        if self.request.method in SAFE_METHODS:
            return GetOrderSerializer
        return CreateOrderSerializer


class OrderFiltersSerializer(serializers.Serializer):
    customer = serializers.IntegerField(min_value=1, required=False)


class CreateGetOrderView(OrderSerializerMixin, generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        orders = Order.objects.filter(customer__is_deleted=False).select_related('customer').order_by('pk')
        filters = OrderFiltersSerializer(data=self.request.query_params)
        filters.is_valid(raise_exception=True)
        params = filters.validated_data
        assert isinstance(params, dict)
        if 'customer' in params:
            orders = orders.filter(customer_id=params['customer'])
        return orders


class OrderDetailView(OrderSerializerMixin, generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Order.objects.filter(customer__is_deleted=False).select_related('customer')


class CreateGetDoctorView(generics.ListCreateAPIView):
    permission_classes = [DoctorDirectoryPermission]
    queryset = Doctor.objects.select_related('user').order_by('pk')

    def get_serializer_class(self):
        if self.request.method in SAFE_METHODS:
            return GetDoctorSerializer
        return CreateDoctorSerializer


class CreateGetPatientView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PatientSerializer
    pagination_class = PatientPagination

    def get_queryset(self):
        patients = Patient.objects.order_by('pk')
        user = self.request.user
        if is_lesson_admin(user):
            return patients
        if is_lesson_doctor(user):
            return patients.filter(doctor__user=user, doctor__is_deleted=False)
        return patients.none()

    def perform_create(self, serializer):
        user = self.request.user
        if is_lesson_admin(user):
            serializer.save()
            return

        doctor = Doctor.objects.filter(user=user).first() if is_lesson_doctor(user) else None
        if doctor is None:
            raise PermissionDenied('Only admins and doctors can create patients.')
        if 'doctor' in serializer.validated_data and serializer.validated_data['doctor'] != doctor:
            raise PermissionDenied('Doctors can only assign patients to themselves.')
        serializer.save(doctor=doctor)

class BookListCreateView(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    generics.GenericAPIView,
):
    queryset = Book.objects.order_by("pk")
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

class BookDetailView(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView,
):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)


class BookCursorListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        books = Book.objects.all()
        paginator = CustomCursorPagination()
        page = paginator.paginate_queryset(books, request, view=self)
        serializer = BookSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)


class BookBrowseView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Book.objects.order_by('pk')
    serializer_class = BookSerializer
    pagination_class = CustomPagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = BookFilter
    search_fields = ['title', 'author__name']
    ordering_fields = ['price', 'pk']
    ordering = ['pk']


class BookLimitListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Book.objects.order_by('pk')
    serializer_class = BookSerializer
    pagination_class = BookLimitPagination


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def book_genre_list(request):
    books = Book.objects.order_by('pk')
    genre = request.query_params.get('genre')
    if genre:
        books = books.filter(genre=genre)
    paginator = CustomPagination()
    page = paginator.paginate_queryset(books, request)
    return paginator.get_paginated_response(BookSerializer(page, many=True).data)


class BookGenreListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = BookSerializer
    pagination_class = CustomPagination

    def get_queryset(self):
        books = Book.objects.order_by('pk')
        genre = self.request.query_params.get('genre')
        if genre:
            books = books.filter(genre=genre)
        return books
