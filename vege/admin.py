from django.contrib import admin

# Register your models here.
from .models import vegetable, Department, StudentID, StudentInfo , StudentReport, Subject
admin.site.register([vegetable, Department, StudentID, StudentInfo])
admin.site.register(Subject)
# below we register the 'StudentReport' model with a custom admin class 'checkstudentreportAdmin' to display specific fields in the admin interface.
class checkstudentreportAdmin(admin.ModelAdmin):
    list_display = ['student_name', 'subject_name', 'student_mark']
admin.site.register(StudentReport, checkstudentreportAdmin)