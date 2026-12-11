from django.contrib.auth import password_validation
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from rest_framework import serializers

from .models import Profile


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True, trim_whitespace=False)


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, trim_whitespace=False)

    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = User
        fields = ('id', 'username', 'email', 'password')

    def validate(self, attrs):
        user = self.Meta.model(username=attrs['username'], email=attrs.get('email', ''))
        try:
            password_validation.validate_password(attrs['password'], user)
        except ValidationError as exc:
            raise serializers.ValidationError({'password': exc.messages}) from exc
        return attrs

    def create(self, validated_data):
        return self.Meta.model.objects.create_user(**validated_data)


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Profile
        fields = ('id', 'user', 'bio', 'location', 'birth_date', 'contact')
        read_only_fields = ('user',)
