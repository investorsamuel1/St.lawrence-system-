from django.contrib import admin
from .models import Examination, GradingSystem, StudentResult

admin.site.register(Examination)
admin.site.register(GradingSystem)
admin.site.register(StudentResult)
