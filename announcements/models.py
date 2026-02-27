from django.db import models
from django.utils.text import slugify
from django_ckeditor_5.fields import CKEditor5Field
from pytils.translit import slugify as cyr_slugify # Для обработки кириллицы в URL

class Announcement(models.Model):
    # Заголовки
    title_ru = models.CharField("Заголовок (RU)", max_length=255)
    title_tk = models.CharField("Заголовок (TK)", max_length=255)
    
    # Слад (делаем один общий для обоих языков, обычно на основе RU)
    slug = models.SlugField("URL (слаг)", max_length=255, unique=True, blank=True, help_text="Заполнится автоматически")
    
    # Контент через CKEditor
    content_ru = CKEditor5Field("Контент (RU)", config_name='extends')
    content_tk = CKEditor5Field("Контент (TK)", config_name='extends')
    
    is_active = models.BooleanField("Активно", default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            # Используем cyr_slugify, чтобы "Новый год" стал "novyy-god"
            self.slug = cyr_slugify(self.title_ru)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_ru

    class Meta:
        verbose_name = "Объявление"
        verbose_name_plural = "Объявления"