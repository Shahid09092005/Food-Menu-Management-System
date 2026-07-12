from django.db import models

# Create your models here.
class vegetable(models.Model):
    # id = models.AutoField(primary_key=True) it take by default but we can also write it explicitly
    recipe_name = models.CharField(max_length=100)
    recipe_price = models.DecimalField(max_digits=10, decimal_places=2)
    recipe_description = models.TextField()
    recipe_image = models.ImageField(upload_to='vege/vegetable_images/')

class Department(models.Model):
    department_id = models.AutoField(primary_key=True) # AutoField is an IntegerField that automatically increments according to available IDs. It is used to create a unique identifier for each record in the database table. In this case, it is used as the primary key for the Department model.
    department_name = models.CharField(max_length=100,unique=True,null=False,blank=False,default="Computer Science")
    
    # __str__ is a special Python method (also called a magic method or dunder method because it has double underscores). 
    # without calling '__str__' then i will return Department object (1) but if i call '__str__' then it will return the department_name of the object.like CSE etc
    def __str__(self): #self means the current object.
        return self.department_name
    class Meta: #Meta is another special class inside a Django model. It tells Django extra information about the model.
        verbose_name = "Department" # this is a human-readable name for the model, which is used in the Django admin interface and other places where the model is displayed.
        ordering = ['department_name'] #  ordering of the model's objects when they are retrieved from the database. In this case, the objects will be ordered by department_name in ascending order. for descending order we can use '-' before the field name like '-department_name'
        # db_table = "department_table"          # Custom database table name
    
class StudentID(models.Model):
    student_id = models.CharField(max_length=20, unique=True, null=False, blank=False)
    def __str__(self):
        return self.student_id
    
class StudentInfo(models.Model):
    student_id=models.OneToOneField(StudentID,on_delete=models.CASCADE,primary_key=True)
    student_department=models.ForeignKey(Department,on_delete=models.CASCADE,related_name="students")
    student_name=models.CharField(max_length=100)
    student_age=models.PositiveIntegerField(default=18)
    student_email=models.EmailField(max_length=100,unique=True,null=False,blank=False)
    student_phone=models.CharField(max_length=15,unique=True,null=False,blank=False)
    student_address=models.TextField()
    def __str__(self): #return just enough info. so that we can identify the object. if we return all the fields then it will be too long and not readable. so we return only the most important fields that can identify the object.
        return f"{self.student_id} | {self.student_name} | {self.student_department}"
    class Meta:
        verbose_name = "Student Information"
        ordering = ['student_id']
        
# student report
# subject
class Subject(models.Model):
    subject_id = models.AutoField(primary_key=True)
    subject_name = models.CharField(max_length=100, unique=True, null=False, blank=False)
    def __str__(self):
        return self.subject_name
#
class StudentReport(models.Model):
    report_id = models.AutoField(primary_key=True)
    student_name = models.ForeignKey(StudentInfo, on_delete=models.CASCADE, related_name="student_reports")
    subject_name =models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="subject_reports")
    student_mark = models.PositiveIntegerField(default=0)
    # student_department we can get from student_name because student_name is a ForeignKey to StudentInfo model and StudentInfo model has a ForeignKey to Department model. so we can get the department of the student from the student_name.
    def __str__(self):
        return f"{self.student_name.student_name} | {self.subject_name.subject_name} | {self.student_mark}"
    # student_name.student_name because student_name is a ForeignKey to StudentInfo model and we want to access the student_name field of StudentInfo model. so we use student_name.student_name
    class Meta:
        verbose_name = "Student Report"
        ordering = ['student_name', 'subject_name']
        unique_together = ('student_name','subject_name')  # Ensure that each student can have only one report per per subject and student. This prevents duplicate reports for the same subject and student combination.


    
    