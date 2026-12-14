from django.contrib import admin
from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'username', 'full_name', 'email', 'role', 'is_active', 'is_account_locked']
    list_filter = ['is_active', 'is_account_locked', 'role']
    search_fields = ['username', 'full_name', 'email']
    # The password is a hash: change it with `manage.py changepassword <username>`
    readonly_fields = ['password', 'last_login']
