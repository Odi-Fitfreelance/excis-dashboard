from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import UserProfile, UserRole, AccessRight


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Profile'
    fk_name = 'user'
    fields = ('role', 'status', 'last_login_display', 'created_by')
    readonly_fields = ('created_at', 'updated_at', 'last_login_display')


class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)
    list_display = ('username', 'email', 'first_name', 'last_name', 'get_role', 'get_status', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'profile__role', 'profile__status')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    
    def get_role(self, obj):
        if hasattr(obj, 'profile') and obj.profile.role:
            return obj.profile.role
        return '-'
    get_role.short_description = 'Role'
    
    def get_status(self, obj):
        if hasattr(obj, 'profile'):
            return obj.profile.get_status_display()
        return '-'
    get_status.short_description = 'Status'


@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ('get_name_display', 'created_at', 'updated_at')
    search_fields = ('name',)
    readonly_fields = ('created_at', 'updated_at')
    
    def get_name_display(self, obj):
        return obj.get_name_display()
    get_name_display.short_description = 'Role Name'


@admin.register(AccessRight)
class AccessRightAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'created_at')
    list_filter = ('category',)
    search_fields = ('name', 'description')
    readonly_fields = ('created_at',)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'status', 'last_login_display', 'created_at')
    list_filter = ('role', 'status', 'created_at')
    search_fields = ('user__username', 'user__email', 'user__first_name', 'user__last_name')
    readonly_fields = ('created_at', 'updated_at', 'last_login_display')
    filter_horizontal = ('access_rights',)
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'role', 'status')
        }),
        ('Access Rights', {
            'fields': ('access_rights', 'custom_rights'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_by', 'last_login_display', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


# Re-register UserAdmin
admin.site.unregister(User)
admin.site.register(User, UserAdmin)