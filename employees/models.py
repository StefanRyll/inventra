from django.db import models

# Create your models here.

class Employee(models.Model):
    last_name = models.CharField(max_length=150)
    first_name = models.CharField(max_length=150)
    employee_number = models.CharField(max_length=50, unique=True)
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.last_name}, {self.first_name}"
    