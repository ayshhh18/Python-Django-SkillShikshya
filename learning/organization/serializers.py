from decimal import Decimal

from rest_framework import serializers

from .models import Course, Instructor, Organization


class OrganizationTextField(serializers.CharField):
    def to_internal_value(self, data):
        if not isinstance(data, str) or not data.strip():
            raise serializers.ValidationError('Provide a non-empty string.')
        return super().to_internal_value(data)


class OrganizationSerializer(serializers.ModelSerializer):
    name = OrganizationTextField(max_length=100, trim_whitespace=False)
    description = OrganizationTextField(trim_whitespace=False)

    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Organization
        fields = ('id', 'name', 'description')

    def validate(self, attrs):
        if self.partial and not attrs:
            raise serializers.ValidationError('Provide name or description to update.')
        return attrs


class InstructorSerializer(serializers.ModelSerializer):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Instructor
        fields = ('id', 'name', 'email', 'organization', 'created_at', 'updated_at')


class OrganizationWithInstructorsSerializer(OrganizationSerializer):
    instructors = InstructorSerializer(many=True, read_only=True)

    class Meta(OrganizationSerializer.Meta):
        fields = (*OrganizationSerializer.Meta.fields, 'created_at', 'updated_at', 'instructors')


class CourseSerializer(serializers.ModelSerializer):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Course
        fields = ('id', 'title', 'description', 'duration_weeks', 'fee', 'start_date',
                  'is_active', 'instructor')
        extra_kwargs = {
            'duration_weeks': {'min_value': 1},
            'fee': {'min_value': Decimal('0')},
        }
