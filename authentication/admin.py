from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as UserAdminBase
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "currency", "created_at", "updated_at")
    list_filter = ("currency", "created_at")
    search_fields = ("user__username", "user__email")
    ordering = ("-created_at",)
    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("User Information", {"fields": ("user",)}),
        ("Preferences", {"fields": ("currency",)}),
        (
            "Timestamps",
            {"fields": ("created_at", "updated_at"), "classes": ("collapse",)},
        ),
    )


# Customize the admin interface if needed
admin.site.unregister(User)


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    fields = ("currency", "created_at", "updated_at")
    readonly_fields = ("created_at", "updated_at")
    extra = 0


class CustomUserAdmin(UserAdminBase):
    inlines = [UserProfileInline]


admin.site.register(User, CustomUserAdmin)
