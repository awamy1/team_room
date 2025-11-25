from django.contrib import admin
from django.contrib.auth import get_user_model

User = get_user_model()

class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'name', 'is_active')
    search_fields = ('username', 'email', 'name')
    list_filter = ('is_active', 'is_staff')

admin.site.register(User, UserAdmin)
