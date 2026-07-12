from django.db import models

# Create your models here.

class Person(models.Model):
    # id = models.AutoField(primary_key=True) it is automatically created by django
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gmail =models.EmailField()
    address = models.CharField(max_length=200)
    image = models.ImageField(upload_to='images/')
    file = models.FileField(upload_to='files/')

class products(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='product_images/')
    pass