from django.contrib import admin
from .models import Loan

# Register your models here.
class LoanAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "employee",
        "equipment",
        "borrowed_at",
        "due_at",
        "returned_at",
        "notes",
        "created_at",
        "updated_at"
        )
    
    search_fields = (
        "employee__first_name",
        "employee__last_name",
        "employee__employee_number",
        "equipment__name",
        "equipment__inventory_number"
    )
    
    list_filter = (
        "borrowed_at",
        "due_at",
        "returned_at",
        "equipment__name"
    )
    
    ordering = (
        "-borrowed_at",
    )


admin.site.register(Loan, LoanAdmin)