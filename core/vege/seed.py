from faker import Faker
from .models import Department, StudentID, StudentInfo
import random


fake = Faker()


# Creating Departments

departments = [
    "Computer Science",
    "Mechanical",
    "Electrical",
    "Civil",
    "Artificial Intelligence",
    "Electronics",
    "Information Technology",
]


for dept in departments:
    Department.objects.get_or_create(
        department_name=dept
    )


# Generate Students

for i in range(10):   # Generate 10 students

    # Create Student ID
    student_id = StudentID.objects.create(
        student_id=f"STU{10+i}"
    )


    # Select random department
    department = random.choice(
        list(Department.objects.all())
    )


    # Create Student Information
    StudentInfo.objects.create(
        student_id=student_id,
        student_department=department,
        student_name=fake.name(),
        student_age=random.randint(18,25),
        student_email=fake.email(),
        student_phone=fake.phone_number()[:15],
        student_address=fake.address()
    )
