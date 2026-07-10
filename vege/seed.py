from faker import Faker
from .models import Department, StudentID, StudentInfo
import random


fake = Faker()

def generate_student_id():
    last_student = StudentID.objects.order_by('-id').first()
    if last_student:
        last_number = int(last_student.student_id.replace("STU", ""))
        return f"STU{last_number + 1}"
    
def seed_data():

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

     # Without get_or_create() → duplicate error ❌
    # With get_or_create() → Django checks existing data and skips duplicates ✅
    for dept in departments:
        Department.objects.get_or_create(
            department_name=dept
        )


    # Generate 10 Students

    for i in range(10):

        # Create Student ID
        new_id = generate_student_id()
        student_id = StudentID.objects.create(
            student_id=new_id
        )


        # Random Department

        department = random.choice(
            list(Department.objects.all())
        )


        # Create Student Information
         # Without get_or_create() → duplicate error ❌
        # With get_or_create() → Django checks existing data and skips duplicates ✅
        StudentInfo.objects.get_or_create(
            student_id=student_id,
            defaults={
                "student_department": department,
                "student_name": fake.name(),
                "student_age": random.randint(18, 25),
                "student_email": fake.email(),
                "student_phone": fake.phone_number()[:15],
                "student_address": fake.address()
            }
        )


    print("10 Student records created successfully!")