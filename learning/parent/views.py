from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Parent
from .serializers import ParentSerializer


class ParentList(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Parent.objects.order_by('pk')
    serializer_class = ParentSerializer


class ParentDetail(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Parent.objects.all()
    serializer_class = ParentSerializer
