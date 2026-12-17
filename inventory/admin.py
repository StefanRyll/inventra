from django.contrib import admin
from .models import Equipment, EquipmentType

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
    
class EquipmentTypeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "description",
        "created_at"
    )
    
    search_fields = (
        "name",
        "description"
    )
    
    ordering = (
        "name",
    )
    
admin.site.register(Equipment, EquipmentAdmin)
admin.site.register(EquipmentType, EquipmentTypeAdmin)