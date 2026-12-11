from rest_framework import serializers

from .models import Parent


class ParentSerializer(serializers.ModelSerializer):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Parent
        fields = ('id', 'first_name', 'last_name', 'address', 'student_name')
