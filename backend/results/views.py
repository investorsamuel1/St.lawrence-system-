from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser

from .models import Examination, GradingSystem, StudentResult
from .serializers import (
    ExaminationSerializer,
    GradingSystemSerializer,
    StudentResultSerializer
)


class ExaminationViewSet(viewsets.ModelViewSet):
    queryset = Examination.objects.all()
    serializer_class = ExaminationSerializer
    permission_classes = [IsAdminUser]


class GradingSystemViewSet(viewsets.ModelViewSet):
    queryset = GradingSystem.objects.all()
    serializer_class = GradingSystemSerializer
    permission_classes = [IsAdminUser]


class StudentResultViewSet(viewsets.ModelViewSet):
    queryset = StudentResult.objects.all()
    serializer_class = StudentResultSerializer
    permission_classes = [IsAdminUser]
