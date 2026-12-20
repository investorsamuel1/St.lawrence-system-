from django.contrib import admin

from .models import (
    AcademicYear,
    ClassLevel,
    Stream,
    Subject,
    TeachingAssignment
)


@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'start_date',
        'end_date',
        'is_current',
    )


@admin.register(ClassLevel)
class ClassLevelAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'level',
        'division',
    )
    list_filter = ('level', 'division')


@admin.register(Stream)
class StreamAdmin(admin.ModelAdmin):
    list_display = ('name', 'class_level')
    list_filter = ('class_level',)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')


@admin.register(TeachingAssignment)
class TeachingAssignmentAdmin(admin.ModelAdmin):
    list_display = (
        'teacher',
        'subject',
        'class_level',
        'stream',
        'academic_year',
    )
    list_filter = ('class_level', 'academic_year')
