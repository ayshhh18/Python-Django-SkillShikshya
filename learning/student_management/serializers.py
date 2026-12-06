from rest_framework import serializers
from .models import Course, Department, Student


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ("id", "name")


class DepartmentCountSerializer(DepartmentSerializer):
    student_count = serializers.IntegerField(read_only=True)

    class Meta(DepartmentSerializer.Meta):
        fields = (*DepartmentSerializer.Meta.fields, "student_count")


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ("id", "name")


class StudentSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(read_only=True)

    class Meta:
        model = Student
        fields = ("id", "name", "age", "department")


class StudentFiltersSerializer(serializers.Serializer):
    min_age = serializers.IntegerField(required=False, min_value=0)
    name = serializers.CharField(required=False, max_length=100)
    department = serializers.CharField(required=False, max_length=100)
    ordering = serializers.ChoiceField(choices=("-age",), required=False)
