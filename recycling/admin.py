from django.contrib import admin
from .models import RecyclingPoint


@admin.register(RecyclingPoint)
class RecyclingPointAdmin(admin.ModelAdmin):
    list_display = ['name', 'address', 'phone', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'address', 'accepted_materials']
