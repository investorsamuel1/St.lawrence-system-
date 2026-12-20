from django.shortcuts import render
from rest_framework import viewsets, filters
from rest_framework.permissions import IsAdminUser

from .models import Teacher
from .serializers import TeacherSerializer

# Create your views here.

class TeacherViewSet(viewsets.ModelViewSet):
    queryset=Teacher.objects.all().order_by('-date_registered')
    serializer_class=TeacherSerializer
    permission_classes=[IsAdminUser]
    filter_backends=[filters.SearchFilter]
    search_fields=[
        'employee_number',
        'first_name',
        'last_name',
        'department',
    ]
