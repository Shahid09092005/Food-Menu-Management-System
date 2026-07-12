from django.contrib import admin

# Register your models here.
from .models import vegetable, Department, StudentID, StudentInfo , StudentReport, Subject
admin.site.register([vegetable, Department, StudentID, StudentInfo])
admin.site.register(Subject)

class checkstudentreportAdmin(admin.ModelAdmin):
    list_display = ['student_name', 'subject_name', 'student_mark']
    list_filter = ['student_name', 'subject_name', 'student_mark']
admin.site.register(StudentReport, checkstudentreportAdmin)