from django.contrib import admin

# Register your models here.
from .models import vegetable, Department, StudentID, StudentInfo
admin.site.register([vegetable, Department, StudentID, StudentInfo])