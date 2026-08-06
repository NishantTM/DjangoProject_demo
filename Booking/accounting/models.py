from django.db import models

# Create your models here.


class Staff(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=13)
    address = models.TextField()
    
    
    
    def __str__(self):
        return self.name
    
    
class Cashier(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    salary = models.FloatField()
    phone = models.CharField(max_length=50)
    address = models.TextField()
    
    def __str__(self):
        return self.name
    
    
class Customer(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    age = models.IntegerField()
    
    
    def __str__(self):
        return super().name
    
    