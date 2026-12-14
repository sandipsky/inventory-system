from django.contrib import admin
from .models import Packing


@admin.register(Packing)
class PackingAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name']
