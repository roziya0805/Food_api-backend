
from django.db import models
from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name


class Booking(models.Model):
    fullname = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    people = models.PositiveIntegerField()

    def __str__(self):
        return self.fullname


class Feedback(models.Model):
    username = models.CharField(max_length=100)
    rating = models.PositiveIntegerField()
    comment = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.username
    
class Food(models.Model):
    name = models.CharField(max_length=100)             
    description = models.TextField()                   
    price = models.DecimalField(max_digits=8, decimal_places=2) 
    image = models.ImageField(upload_to='foods/', blank=True, null=True) 

    def __str__(self):
        return self.name
# Create your models here.
