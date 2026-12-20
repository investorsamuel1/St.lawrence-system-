from rest_framework import viewsets
from rest_framework import permissions
from rest_framework import viewsets, permissions, filters


from .models import Student
from .serializers import StudentSerializer

# Create your views here.
class StudentViewSet(viewsets.ModelViewSet):
    queryset=Student.objects.all().order_by('-date_registered')
    serializer_class=StudentSerializer
    permission_classes=[permissions.IsAdminUser]

    filter_backends=[filters.SearchFilter]

    search_fields=[
        'admission_number',
        'first_name',
        'last_name',
        'student_class',
        'parent_name',
    ]
