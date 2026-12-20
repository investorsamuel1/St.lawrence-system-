from django.contrib import admin
from .models import Teacher


# Register your models here.
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display=(
        'employee_number',
        'first_name',
        'last_name',
        'department',
        'is_active',
    )

    search_fields=(
        'employee_number',
        'first_name',
        'last_name',
    )

    list_filter=('department', 'is_active')