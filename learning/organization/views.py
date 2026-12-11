from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.views import APIView

from .models import Course, Instructor, Organization
from .serializers import (
    CourseSerializer, InstructorSerializer, OrganizationSerializer,
    OrganizationWithInstructorsSerializer,
)


def organization_errors(serializer):
    return JsonResponse({
        'errors': {
            'body' if field == 'non_field_errors' else field: messages[0]
            for field, messages in serializer.errors.items()
        }
    }, status=400)


class OrganizationList(APIView):
    def get(self, request):
        organizations = Organization.objects.order_by('pk')
        return JsonResponse({
            'message': 'Organizations retrieved successfully',
            'organizations': OrganizationSerializer(organizations, many=True).data,
        })

    def post(self, request):
        serializer = OrganizationSerializer(data=request.data)
        if not serializer.is_valid():
            return organization_errors(serializer)
        organization = serializer.save()
        assert isinstance(organization, Organization)
        return JsonResponse({
            'message': 'Organization created successfully',
            'organization_id': organization.pk,
            'organization_name': organization.name,
            'description': organization.description,
        }, status=201)


class OrganizationDetail(APIView):
    def get(self, request, pk):
        organization = get_object_or_404(Organization, pk=pk)
        return JsonResponse(OrganizationSerializer(organization).data)

    def update(self, request, pk, partial):
        organization = get_object_or_404(Organization, pk=pk)
        serializer = OrganizationSerializer(organization, data=request.data, partial=partial)
        if not serializer.is_valid():
            return organization_errors(serializer)
        serializer.save()
        return JsonResponse(serializer.data)

    def put(self, request, pk):
        return self.update(request, pk, partial=False)

    def patch(self, request, pk):
        return self.update(request, pk, partial=True)

    def delete(self, request, pk):
        get_object_or_404(Organization, pk=pk).delete()
        return HttpResponse(status=204)


# Operation 6: search by part of the name, ignoring upper/lower case.
@api_view(['GET'])
def organization_search(request):
    name = request.query_params.get('name', '').strip()
    if not name:
        return JsonResponse({'error': 'Provide a name query parameter.'}, status=400)
    organizations = Organization.objects.filter(name__icontains=name).order_by('pk')
    return JsonResponse({
        'organizations': OrganizationSerializer(organizations, many=True).data,
    })


# Operation 7: return the number of organizations.
@api_view(['GET'])
def organization_count(request):
    return JsonResponse({'count': Organization.objects.count()})


# Operation 8: return the most recently CREATED organization.
@api_view(['GET'])
def organization_latest(request):
    organization = Organization.objects.order_by('-created_at', '-pk').first()
    if organization is None:
        return JsonResponse({'error': 'No organizations exist yet.'}, status=404)
    return JsonResponse(OrganizationSerializer(organization).data)


# Operation 9: list records created today in the project's time zone.
@api_view(['GET'])
def organization_today(request):
    today = timezone.localdate()
    organizations = Organization.objects.filter(created_at__date=today).order_by('pk')
    return JsonResponse({
        'date': today.isoformat(),
        'organizations': OrganizationSerializer(organizations, many=True).data,
    })



class OrganizationWithInstructorsList(generics.ListCreateAPIView):
    queryset = Organization.objects.prefetch_related('instructors').order_by('pk')
    serializer_class = OrganizationWithInstructorsSerializer


class OrganizationWithInstructorsDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Organization.objects.prefetch_related('instructors')
    serializer_class = OrganizationWithInstructorsSerializer


class InstructorList(generics.ListCreateAPIView):
    queryset = Instructor.objects.order_by('pk')
    serializer_class = InstructorSerializer


class InstructorDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Instructor.objects.all()
    serializer_class = InstructorSerializer


class CourseList(APIView):
    def get(self, request):
        courses = Course.objects.order_by('pk')
        return JsonResponse({'courses': CourseSerializer(courses, many=True).data})

    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        course = serializer.save()
        assert isinstance(course, Course)
        return JsonResponse({
            'message': 'Course created successfully',
            'course_id': course.pk,
            'title': course.title,
        }, status=201)


class CourseDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class ListCreateOrganization(OrganizationWithInstructorsList):
    permission_classes = [IsAuthenticatedOrReadOnly]
