# home_auth/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from .models import CustomUser
from .models import PasswordResetRequest


class CustomUserAdmin(DefaultUserAdmin):
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),  # Login details
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),  # Personal details
        ('Roles', {'fields': ('is_student', 'is_teacher', 'is_admin')}),  # Role fields
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'is_authorized',  # Add is_authorized here
                                    'groups', 'user_permissions')}),  # Admin permissions
    )

   
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'is_authorized', 
                      'is_student', 'is_teacher', 'is_admin')
        }),
    )

   
    list_display = (
        'username', 'email', 'first_name', 'last_name', 'is_authorized',
        'is_student', 'is_teacher', 'is_admin', 'is_staff', 'is_superuser'
    )

   
    list_filter = (
        'is_student', 'is_teacher', 'is_admin', 'is_authorized', 
        'is_staff', 'is_superuser'
    )

    # Search fields
    search_fields = ('username', 'email', 'first_name', 'last_name')

    # Customize queryset to separate superusers and staff in the admin list view
    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        if request.user.is_superuser:
            return queryset  # Superusers see all users
        return queryset.filter(is_superuser=False)  

admin.site.register(CustomUser, CustomUserAdmin)

@admin.register(PasswordResetRequest)
class PasswordResetRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'email', 'token', 'created_at', 'is_valid')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'email', 'token')
    readonly_fields = ('token', 'created_at')
    
    def is_valid(self, obj):
        return obj.is_valid()
    is_valid.boolean = True
    is_valid.short_description = 'Is Valid'


