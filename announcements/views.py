from django.shortcuts import render, get_object_or_404
from django.utils import translation
from .models import Announcement

def announcement_detail(request, slug):
    announcement = get_object_or_404(Announcement, slug=slug, is_active=True)
    cur_lang = translation.get_language() # Получаем текущий язык (ru или tk)

    # Выбираем нужные поля динамически
    if cur_lang == 'tk':
        display_title = announcement.title_tk
        display_content = announcement.content_tk
    else:
        display_title = announcement.title_ru
        display_content = announcement.content_ru

    context = {
        'title': display_title,
        'content': display_content,
        'created_at': announcement.created_at
    }
    
    return render(request, 'announcements/detail.html', context)