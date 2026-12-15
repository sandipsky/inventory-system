from django.contrib import admin
from .models import BonusInfo, Product


class BonusInfoInline(admin.TabularInline):
    model = BonusInfo
    extra = 0


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'code', 'unit', 'category', 'selling_price', 'is_active']
    list_filter = ['is_active', 'category']
    search_fields = ['name', 'code', 'barcode']
    inlines = [BonusInfoInline]
