from django.db import models

# Create your models here.
class Teacher(models.Model):

    GENDER_CHOICES=[
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]

    employee_number=models.CharField(
        max_length=20,
        unique=True
    )
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    gender=models.CharField(max_length=10, choices=GENDER_CHOICES)
    email=models.EmailField(blank=True)
    phone_number=models.CharField(max_length=20, blank=True, null=True)
    department=models.CharField(max_length=100)
    subjects_taught=models.CharField(max_length=200)
    date_employed=models.DateField()
    is_active=models.BooleanField(default=True)
    date_registered=models.DateTimeField(auto_now_add=True)

    profile_photo=models.ImageField(upload_to='teachers/', 
                                    blank=True,
                                    null=True)

    def __str__(self):
        return f"{self.first_name}{self.last_name}"