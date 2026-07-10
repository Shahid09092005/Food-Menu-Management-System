from django.contrib import admin

# Register your models here.
from .models import Person,products
admin.site.register([Person,products])