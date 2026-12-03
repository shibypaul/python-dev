from django.db import models

# Create your models here.

class Register(models.Model):
    name=models.CharField(max_length=100)
    address=models.CharField(max_length=200)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

class Contacts(models.Model):
    regid = models.ForeignKey(Register,on_delete=models.CASCADE)
    contactname=models.CharField(max_length=100)    
    contactphone=models.CharField(max_length=100)
    contactemail=models.CharField(max_length=100)
    
class gallery(models.Model):
    regid = models.ForeignKey(Register,on_delete=models.CASCADE)
    photo = models.FileField(upload_to='media')

