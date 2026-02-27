from django.contrib import admin
from .models import Announcement

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title_ru', 'is_active', 'created_at')
    # Автозаполнение слага на основе русской версии заголовка
    prepopulated_fields = {'slug': ('title_ru',)} 
    search_fields = ('title_ru', 'title_tk')