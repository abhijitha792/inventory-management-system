from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'company', 'role', 'created_at')
    list_filter = ('role', 'company')
    search_fields = ('user__username', 'user__email')
# Register your models here.
