from django.db import models

# Create your models here.
class vegetable(models.Model):
    # id = models.AutoField(primary_key=True) it take by default but we can also write it explicitly
    recipe_name = models.CharField(max_length=100)
    recipe_price = models.DecimalField(max_digits=10, decimal_places=2)
    recipe_description = models.TextField()
    recipe_image = models.ImageField(upload_to='vege/vegetable_images/')
