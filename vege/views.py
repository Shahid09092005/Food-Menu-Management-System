from django.shortcuts import render,redirect
from .models import vegetable ,StudentReport
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import *


# Create your views here.
@login_required(login_url='/login_recipe')
def recipe(request):
    if request.method == 'POST':
        # Handle form submission here
        # You can access form data using request.POST dictionary
    # to take data from frontend and send to backend
        data=request.POST
        recipe_name=data.get('recipe_name')
        recipe_price=data.get('recipe_price')
        recipe_description=data.get('recipe_description')
        recipe_image = request.FILES.get('recipe_image')

        # vegtable.objects.create will create a new instance of the vegetable model and save it to the database. The create() method is a shortcut for creating and saving an object in one step.
        # It takes the field names as keyword arguments and assigns the corresponding values to those fields.
        vegetable.objects.create(
            recipe_name=recipe_name,
            recipe_price=recipe_price,
            recipe_description=recipe_description,
            recipe_image=recipe_image
        )
        # IMPORTANT: return after POST
        return redirect('/recipe')   # or return render(...)
        # now data pass to html page and show in html page
    data_query=vegetable.objects.all()
    # searching
    if request.GET.get('search_query'):
        search_query = request.GET.get('search_query')
        data_query = vegetable.objects.filter(recipe_name__icontains=search_query)
    return render(request, 'recipe.html', context={'data_query': data_query , 'page':"Recipe Page"})

@login_required(login_url='/login_recipe')
def delete_recipe(request, recipe_id):
    # Retrieve the recipe object based on the provided recipe_id
    recipe = vegetable.objects.get(id=recipe_id)
    
    # Delete the recipe object from the database
    recipe.delete()
    
    # Redirect back to the recipe page after deletion
    return redirect('/recipe')

@login_required(login_url='/login_recipe')
# update the recipe  
def update_recipe(request, recipe_id):
    # Retrieve the recipe object based on the provided recipe_id
    recipe_data = vegetable.objects.get(id=recipe_id)
    # We use again 'post' method because we want to update the recipe and we want to send the updated data to the backend so we use post method
    if request.method == 'POST':
        # why request.POST because we want to send the updated data to the backend so we use post method
        data = request.POST
        recipe_data.recipe_name = data.get('recipe_name')
        recipe_data.recipe_price = data.get('recipe_price')
        recipe_data.recipe_description = data.get('recipe_description')
        
        # Check if a new image is uploaded
        if 'recipe_image' in request.FILES:
            recipe_data.recipe_image = request.FILES['recipe_image']
        
        # Save the updated recipe object to the database
        recipe_data.save()
        
        # Redirect back to the recipe page after updating
        return redirect('/recipe')
    
    # If it's a GET request, render the update form with existing recipe data
    page_title = "Update Recipe"
    return render(request, 'update_recipe.html', context={'recipe_data': recipe_data, 'page': page_title})
 # try to create separate for the searching recipe a
# login_page
def login_recipe(request):
    if request.method == 'POST':

        data = request.POST
        userMail = data.get('gmail')
        userPassword = data.get('password')

        # print("Entered Email:", userMail)

        userCheck = User.objects.filter(username=userMail).first()

        # print("Found User:", userCheck)

        if userCheck is not None:

            if userCheck.check_password(userPassword):
                messages.success(request, "Login successful.")
                user = authenticate(request, username=userMail, password=userPassword)
                if user is not None:
                    login(request, user)
                    return redirect('/recipe')
                else:
                    messages.error(request, "Authentication failed.")

            else:
                messages.error(request, "Invalid password.")

        else:
            messages.error(request, "User does not exist.")

    return render(request, 'login.html', context={'page': "Login Page"})
# register_page
def register_recipe(request):
    if request.method == 'POST':
        # Handle form submission here
        # You can access form data using request.POST dictionary
        data=request.POST
        fullname=data.get('fullname')
        gmail=data.get('gmail')
        password=data.get('password')
        confirm_password = data.get('confirm_password')
        # username is unique so we can use gmail as username
        username=gmail 
        # check if user is exist or not
        user=User.objects.filter(username=username).first()
        if user:
            messages.error(request, "User already exists.")
            return render(request,'register.html',context={'page':"Register Page"})
        else:
            if password != confirm_password:
                messages.error(request, "Password does not match.")
                return render(request,'register.html',context={'page':"Register Page"})
            user = User.objects.create_user(
                    first_name=fullname,
                    email=gmail,
                    username=username,
                    password=password
                    )
            user.save()
            return redirect('/login_recipe')
    return render(request,'register.html',context={'page':"Register Page"})
# lgogout_recipe 
def logout_recipe(request):
    # Log out the user
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('login_page')   # use your login url name

# student_report_page 
# def get_student_report(request):
#     # Fetcha ll student reports from the database
#     dataquery = StudentReport.objects.all()
#     paginator = Paginator(dataquery, 25)  # Show 25 contacts per page.
#     page_number = request.GET.get("page")
#     page_obj = paginator.get_page(page_number)
#     return render(request, 'student.html', context={"page_obj": page_obj,'dataquery': dataquery, 'page': "Student Report Page"})
#     #
def get_student_report(request):
    # Fetch all student reports from the database
    dataquery = StudentReport.objects.all()

    #  Search functionality
    search = request.GET.get('search')
    if search:
        dataquery = dataquery.filter(
            Q(student_name__student_name__icontains=search) |
            Q(subject_name__subject_name__icontains=search) |
            Q(student_mark__icontains=search) |
            Q(student_name__student_department__department_name__icontains=search)
        )
    
    # PAGINATION
    # Show 25 records per page
    paginator = Paginator(dataquery, 10)
    # Get current page number from URL (?page=2)
    page_number = request.GET.get("page")
    # Get the page object
    page_obj = paginator.get_page(page_number)

    return render(request,'student.html',{"page_obj": page_obj,"page": "Student Report Page"})

def student_report_detail(request,student_id):
    # Fetch the specific student report based on the provided report_id
    # student_report = StudentReport.objects.get(student_name__student_id__student_id=stud_id)
    student_report = StudentReport.objects.filter(student_name__student_id__student_id=student_id)
    # now student_report is a QuerySet
    marks_obtain = student_report.aggregate(marks_obtain=Sum('student_mark'))
    total_subject = student_report.aggregate(total_subject=Count('subject_name'))
    total_marks = total_subject['total_subject']*100
    percentage = (marks_obtain['marks_obtain'] / total_marks)
    percentage = round(percentage * 100, 2)  # Convert to percentage and round to 2 decimal places
    # status of studen whether is pass or fail
    status="Pass"
    for mk in student_report :
        if (mk.student_mark <33):
            status="Fail"
            break
    if percentage<33:
        status = "Fail"
    return render(request, 'student_detail.html', context={"student_report": student_report,"marks_obtain":marks_obtain,"total_marks":total_marks,"percentage":percentage,"status":status, "page": "Student Report Detail"})