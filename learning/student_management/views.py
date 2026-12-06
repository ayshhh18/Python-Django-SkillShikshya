from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Department, Student
from .serializers import CourseSerializer, DepartmentCountSerializer, StudentFiltersSerializer, StudentSerializer


@api_view(["GET"])
def student_list(request):
    filters = StudentFiltersSerializer(data=request.query_params)
    filters.is_valid(raise_exception=True)
    params = filters.validated_data
    assert isinstance(params, dict)
    students = Student.objects.select_related("department").order_by("pk")
    if "min_age" in params:
        students = students.filter(age__gt=params["min_age"])
    if "name" in params:
        students = students.filter(name__icontains=params["name"])
    if "department" in params:
        students = students.filter(department__name__iexact=params["department"])
    if "ordering" in params:
        students = students.order_by(params["ordering"], "pk")
    return Response(StudentSerializer(students, many=True).data)


@api_view(["GET"])
def student_detail(request, pk):
    student = get_object_or_404(Student.objects.select_related("department"), pk=pk)
    return Response(StudentSerializer(student).data)


@api_view(["GET"])
def department_student_counts(request):
    departments = Department.objects.annotate(student_count=Count("students")).order_by("name")
    return Response(DepartmentCountSerializer(departments, many=True).data)


@api_view(["GET"])
def student_courses(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return Response(CourseSerializer(student.courses.order_by("name", "pk"), many=True).data)


@api_view(["GET"])
def average_student_age(request):
    return Response(Student.objects.aggregate(average_age=Avg("age")))
