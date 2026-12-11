from rest_framework import generics, serializers
from rest_framework.permissions import IsAuthenticated

from .models import Student


class StudentEnrollmentSerializer(serializers.ModelSerializer):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Student
        fields = ('id', 'name', 'age', 'department', 'courses', 'email',
                  'enrollment_date', 'grade', 'address', 'contact')


class StudentEnrollmentList(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Student.objects.prefetch_related('courses').order_by('pk')
    serializer_class = StudentEnrollmentSerializer


class StudentEnrollmentDetail(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Student.objects.prefetch_related('courses')
    serializer_class = StudentEnrollmentSerializer
