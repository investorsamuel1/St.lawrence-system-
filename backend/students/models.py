from django.db import models

# Create your models here.
class Student(models.Model):
    admission_number=models.CharField(
        max_length=20,
        unique=True
    )

    first_name=models.CharField(
        max_length=100
    )
    last_name=models.CharField(
        max_length=100
    )

    date_of_birth=models.DateField()
    gender=models.CharField(max_length=10)

    student_class=models.CharField(max_length=20)
    parent_name=models.CharField(max_length=150)
    parent_contact=models.CharField(max_length=20)

    date_registered=models.DateTimeField(auto_now_add=True)
    profile_photo=models.ImageField(
        upload_to='students/',
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.first_name}{self.last_name}"

