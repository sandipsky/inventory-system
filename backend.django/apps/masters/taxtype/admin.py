from django.contrib import admin
from .models import TaxType


@admin.register(TaxType)
class TaxTypeAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'tax_rate', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name']
