from django.db import models
from django.core.exceptions import ValidationError

from students.models import Student
from academics.models import (
    Subject,
    ClassLevel,
    AcademicYear
)


class Examination(models.Model):

    EXAM_TYPES = [
        ('BEGINNING', 'Beginning of Term'),
        ('MIDTERM', 'Mid Term'),
        ('ENDTERM', 'End of Term'),
        ('MOCK', 'Mock Examination'),
    ]

    name = models.CharField(max_length=100)

    exam_type = models.CharField(
        max_length=20,
        choices=EXAM_TYPES
    )

    term = models.PositiveSmallIntegerField()

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.PROTECT
    )

    class_level = models.ForeignKey(
        ClassLevel,
        on_delete=models.PROTECT
    )

    exam_date = models.DateField()

    def __str__(self):
        return f"{self.name} - {self.class_level}"


class GradingSystem(models.Model):

    grade = models.CharField(max_length=5)

    minimum_mark = models.PositiveSmallIntegerField()
    maximum_mark = models.PositiveSmallIntegerField()

    points = models.PositiveSmallIntegerField()

    remark = models.CharField(max_length=100)
    def clean(self):
     if self.minimum_mark > self.maximum_mark:
        raise ValidationError(
            "Minimum mark cannot exceed maximum mark."
        )

     overlapping =GradingSystem.objects.exclude(
      pk=self.pk
    ).filter(
        minimum_mark__lte=self.maximum_mark,
        maximum_mark__gte=self.minimum_mark
    )

     if overlapping.exists():
        raise ValidationError(
            "This grading range overlaps an existing grade."
        )

    def __str__(self):
        return self.grade


class StudentResult(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    examination = models.ForeignKey(
        Examination,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.PROTECT
    )

    marks = models.PositiveSmallIntegerField()

    grade = models.ForeignKey(
        GradingSystem,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )
    def save(self, *args, **kwargs):
        if not 0 <= self.marks <= 100:
          raise ValueError("Marks must be between 0 and 100.")

        self.grade = GradingSystem.objects.filter(
        minimum_mark__lte=self.marks,
        maximum_mark__gte=self.marks
    ).first()

        super().save(*args, **kwargs)

    teacher_comment = models.TextField(blank=True)

    date_recorded = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.subject}"
