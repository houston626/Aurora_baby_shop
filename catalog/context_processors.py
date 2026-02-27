from django.conf import settings
from .models import Category

def global_settings(request):
    return {
        'categories': Category.objects.all(),
        'CURRENCY': settings.CURRENCY
    }