from django.contrib import admin
from .models import Student

# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=(
        'admission_number',
        'first_name',
        'last_name',
        'student_class',
        'gender',
    )

    search_fields=(
        'admission_number',
        'first_name',
        'last_name',
    )

    list_filter=('student_class', 'gender')
