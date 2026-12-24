from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CostomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (
            "System Role", 
            {"fields": ("role",)}
        ),
    )

    list_display = (
        "username",
        "email",
        "role",
        "is_staff"
    )
