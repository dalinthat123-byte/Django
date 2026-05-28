from django.db import models

# Create your models here.

class Food(models.Model):
    code = models.CharField(max_length=20)
    name_of_food = models.CharField(max_length=100)
    image = models.ImageField(upload_to='list/', default="")
    description = models.TextField()
    prepare_time = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'Food: {self.name_of_food}'

class Product(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='list/', default="")
    description = models.TextField()
    prepare = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'Food: {self.name}'

