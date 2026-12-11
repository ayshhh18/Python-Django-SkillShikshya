from rest_framework import serializers

from .models import Teaching


class TeachingSerializer(serializers.ModelSerializer):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Teaching
        fields = ('id', 'name', 'faculty', 'shift')
