from django.contrib import admin
from .models import Account, AccountType


@admin.register(AccountType)
class AccountTypeAdmin(admin.ModelAdmin):
    list_display = ['id', 'heading', 'name']
    list_filter = ['heading']


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ['id', 'account_code', 'account_name', 'account_type', 'parent',
                    'is_active', 'is_system_generated']
    list_filter = ['account_type', 'is_active', 'is_system_generated']
    search_fields = ['account_name', 'account_code']
