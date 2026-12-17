from django.db import models

# Create your models here.
class EquipmentType(models.Model):

    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class Equipment(models.Model):

    CONDITION_CHOICES = [
        ("operational", "Operational"),
        ("defective", "Defective"),
        ("under_repair", "Under Repair")
    ]

    name = models.CharField(max_length=150)
    inventory_number = models.CharField(max_length=50, unique=True)
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name}, {self.inventory_number}"