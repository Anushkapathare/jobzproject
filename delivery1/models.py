from django.db import models

# Create your models here.


class User(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=15)
    address = models.CharField(max_length=200)

class Company(models.Model):
    company_name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    contact = models.CharField(max_length=15)
    website = models.CharField(max_length=200)
    industry = models.CharField(max_length=100)
    description = models.CharField(max_length=500)