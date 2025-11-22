from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'gender', 'ip_address')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('gender',)
