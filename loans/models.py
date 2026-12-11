from django.db import models
from django.utils import timezone
from employees.models import Employee
from inventory.models import Equipment

# Create your models here.
class Loan(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.PROTECT)
    equipment = models.ForeignKey(Equipment, on_delete=models.PROTECT)
    borrowed_at = models.DateTimeField(default=timezone.now)
    due_at = models.DateTimeField(null=True, blank=True)
    returned_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)