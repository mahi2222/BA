from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'user_code', 'mobile_number', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('mobile_number', 'country_code', 'pin_code', 'user_code')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('mobile_number', 'country_code', 'pin_code')}),
    )
    readonly_fields = ['user_code']

admin.site.register(CustomUser, CustomUserAdmin)
