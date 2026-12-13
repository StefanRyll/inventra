from django.contrib import admin
from .models import Employee

# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "last_name", 
        "first_name", 
        "employee_number", 
        "is_active", 
        "created_at", 
        "updated_at"
        )

    search_fields = (
        "first_name", 
        "last_name", 
        "employee_number"
    )
    
    list_filter = (
        "is_active", 
        "created_at", 
        "updated_at"
    )
    
    ordering = (
        "last_name", 
        "first_name", 
        "employee_number"
    )
    
admin.site.register(Employee, EmployeeAdmin)