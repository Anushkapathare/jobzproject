
from django.db import models


class Customer(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=15)
    address = models.CharField(max_length=200)

    def __str__(self):
        return self.username


class Company(models.Model):
    company_name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    contact = models.CharField(max_length=15)
    website = models.CharField(max_length=200)
    industry = models.CharField(max_length=100)
    description = models.CharField(max_length=500)


class JobNotification(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=150)
    skills = models.CharField(max_length=500)
    experience = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=6, decimal_places=2)
    deadline = models.DateField()
    description = models.TextField()

    def __str__(self):
        return self.title


# Relationship for saving jobs
Customer.add_to_class(
    'saved_jobs',
    models.ManyToManyField(
        JobNotification,
        blank=True,
        related_name='saved_by'
    )
)
