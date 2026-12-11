from django.contrib.auth.models import Group
from django.db import IntegrityError, transaction
from rest_framework import serializers

from authentication.serializers import UserSerializer
from .models import Book, Customer, Doctor, Order, Patient

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Customer
        fields = ('id', 'name', 'email', 'phone')


class CreateOrderSerializer(serializers.ModelSerializer):
    customer = serializers.PrimaryKeyRelatedField(queryset=Customer.objects.all())

    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Order
        fields = ('id', 'customer', 'order_date', 'total_amount')


class GetOrderSerializer(CreateOrderSerializer):
    customer = CustomerSerializer(read_only=True)


class GetDoctorSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Doctor
        fields = ('id', 'user', 'name', 'specialization', 'email', 'phone')


class CreateDoctorSerializer(GetDoctorSerializer):
    account = UserSerializer(write_only=True)

    class Meta(GetDoctorSerializer.Meta):
        fields = (*GetDoctorSerializer.Meta.fields, 'account')

    def create(self, validated_data):
        account = validated_data.pop('account')
        try:
            with transaction.atomic():
                user = UserSerializer().create(account)
                group, _ = Group.objects.get_or_create(name='doctor')
                user.groups.add(group)
                return Doctor.objects.create(user=user, **validated_data)
        except IntegrityError as exc:
            if UserSerializer.Meta.model.objects.filter(username=account['username']).exists():
                raise serializers.ValidationError(
                    {'account': {'username': 'This username is already in use.'}}
                ) from exc
            raise


class PatientSerializer(serializers.ModelSerializer):
    doctor = serializers.PrimaryKeyRelatedField(queryset=Doctor.objects.all(), required=False, allow_null=True)

    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Patient
        fields = ('id', 'name', 'age', 'gender', 'email', 'phone', 'doctor')


class BookSerializer(serializers.ModelSerializer):
    class Meta: # pyright: ignore[reportIncompatibleVariableOverride]
        model = Book
        fields = ('id', 'title', 'pages', 'genre', 'price', 'author')