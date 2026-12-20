from django.db import models
from django.core.exceptions import ValidationError
from teachers.models import Teacher


class AcademicYear(models.Model):
    name = models.CharField(max_length=20, unique=True)
    start_date = models.DateField()
    end_date = models.DateField()
    is_current = models.BooleanField(default=False)

    def clean(self):
        if self.end_date <= self.start_date:
            raise ValidationError(
                "End date must be after start date."
            )

    def __str__(self):
        return self.name


class ClassLevel(models.Model):

    LEVEL_CHOICES = [
        ('O_LEVEL', 'Ordinary Level'),
        ('A_LEVEL', 'Advanced Level'),
    ]

    DIVISION_CHOICES = [
        ('ARTS', 'Arts'),
        ('SCIENCES', 'Sciences'),
    ]

    name = models.CharField(max_length=20)

    level = models.CharField(
        max_length=10,
        choices=LEVEL_CHOICES
    )

    division = models.CharField(
        max_length=10,
        choices=DIVISION_CHOICES,
        blank=True,
        default=''
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['name', 'division'],
                name='unique_class_division'
            )
        ]

    def clean(self):
        if self.level == 'O_LEVEL':
            if self.name not in ['S1', 'S2', 'S3', 'S4']:
                raise ValidationError(
                    "O-Level classes must be S1 to S4."
                )
            if self.division:
                raise ValidationError(
                    "O-Level classes cannot have Arts or Sciences divisions."
                )

        elif self.level == 'A_LEVEL':
            if self.name not in ['S5', 'S6']:
                raise ValidationError(
                    "A-Level classes must be S5 or S6."
                )
            if not self.division:
                raise ValidationError(
                    "A-Level classes must have Arts or Sciences division."
                )

    def __str__(self):
        if self.division:
            return f"{self.name} {self.division}"
        return self.name


class Stream(models.Model):

    STREAM_CHOICES = [
        ('East', 'East'),
        ('West', 'West'),
        ('North', 'North'),
    ]

    name = models.CharField(
        max_length=50,
        choices=STREAM_CHOICES
    )

    class_level = models.ForeignKey(
        ClassLevel,
        on_delete=models.CASCADE,
        related_name='streams'
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['name', 'class_level'],
                name='unique_stream_per_class'
            )
        ]

    def clean(self):
        if self.class_level.level != 'O_LEVEL':
            raise ValidationError(
                "Streams are only available for O-Level classes."
            )

    def __str__(self):
        return f"{self.class_level} - {self.name}"


class Subject(models.Model):

    name = models.CharField(max_length=100, unique=True)

    code = models.CharField(
        max_length=20,
        unique=True
    )

    def __str__(self):
        return self.name


class TeachingAssignment(models.Model):

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.PROTECT,
        related_name='teaching_assignments'
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.PROTECT,
        related_name='teaching_assignments'
    )

    stream = models.ForeignKey(
        Stream,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    class_level = models.ForeignKey(
        ClassLevel,
        on_delete=models.CASCADE
    )

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.PROTECT
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    'teacher',
                    'subject',
                    'class_level',
                    'stream',
                    'academic_year'
                ],
                name='unique_teaching_assignment'
            )
        ]

    def clean(self):
        if self.class_level.level == 'O_LEVEL':
            if not self.stream:
                raise ValidationError(
                    "O-Level teaching assignments require a stream."
                )
            if self.stream.class_level_id != self.class_level_id:
                raise ValidationError(
                    "The stream must belong to the selected class."
                )

        elif self.class_level.level == 'A_LEVEL':
            if self.stream:
                raise ValidationError(
                    "A-Level teaching assignments do not use O-Level streams."
                )

    def __str__(self):
        return (
            f"{self.teacher} - {self.subject} - "
            f"{self.class_level}"
        )


