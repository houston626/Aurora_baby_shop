from .models import Announcement

def announcements_processor(request):
    # Берем последние 5 активных объявлений
    return {
        'announcements': Announcement.objects.filter(is_active=True).order_by('-created_at')[:5]
    }