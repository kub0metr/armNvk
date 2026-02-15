from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('telegram_id', 'first_name', 'last_name', 'telegram_username',)
    search_fields = ('first_name', 'last_name', 'telegram_username', 'telegram_id')
    readonly_fields = ['telegram_id']
