from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def index(request):
    people = [
        {'name': 'Alice', 'age': 30 , 'hobbies': ['Reading', 'Traveling', 'Cooking'], 'state': 'California'},
        {'name': 'Bob', 'age': 12 , 'hobbies': ['Gaming', 'Hiking', 'Photography'], 'state': 'New York'},
        {'name': 'Charlie', 'age': 35  , 'hobbies': ['Swimming', 'Cycling', 'Gardening'], 'state': 'Texas'},
        {'name': 'David', 'age': 28 , 'hobbies': ['Running', 'Painting', 'Music'], 'state': 'Florida'},
        {'name': 'Eve', 'age': 32 , 'hobbies': ['Yoga', 'Dancing', 'Writing'], 'state': 'Washington'},
            ]
    page= "Index page"
    return render(request, 'index.html' ,  context={'people': people, 'page':page})

def success_page(request):
    return HttpResponse("<h1>Success! You have reached the success page.</h1>")

def home(request):
    page= "Home page"
    return render(request, 'index.html' , context = {'page' : page} )

def contact(request):
    page= "Contact page"
    return render(request, 'contact.html', context = {'page' : page} )

def about(request):
    page= "About page"
    return render(request, 'about.html', context = {'page' : page} )
