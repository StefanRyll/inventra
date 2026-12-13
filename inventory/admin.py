from django.contrib import admin
from .models import Equipment

# Register your models here.
class EquipmentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "inventory_number",
        "condition",
        "is_active",
        "created_at",
        "updated_at"
        )

    search_fields = (
        "name",
        "inventory_number"
    )
    
    list_filter = (
        "condition",
        "is_active", 
        "created_at", 
        "updated_at"
    )
    
    ordering = (
        "name",
        "inventory_number"
    )
    
admin.site.register(Equipment, EquipmentAdmin)