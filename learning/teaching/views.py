from rest_framework import generics

from .models import Teaching
from .serializers import TeachingSerializer


class TeachingList(generics.ListCreateAPIView):
    queryset = Teaching.objects.order_by('pk')
    serializer_class = TeachingSerializer


class TeachingDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Teaching.objects.all()
    serializer_class = TeachingSerializer
