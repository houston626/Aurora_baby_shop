from django.db import models
from PIL import Image as PilImage

class Banner(models.Model):
    title_ru = models.CharField(max_length=200, verbose_name="Заголовок (RU)")
    title_tk = models.CharField(max_length=200, verbose_name="Заголовок (TK)")
    image = models.ImageField(upload_to='banners/', verbose_name="Баннер")
    link = models.CharField(max_length=200, blank=True, help_text="Куда ведет (например: /catalog/AB-123/)", verbose_name="Ссылка")
    active = models.BooleanField(default=True, verbose_name="Активен")

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.image:
            # Используем PilImage вместо Image
            img = PilImage.open(self.image.path) 
            if img.width > 1200:
                img.thumbnail((1200, 1200), PilImage.Resampling.LANCZOS)
                img.save(self.image.path, quality=75, optimize=True)

    class Meta:
        verbose_name = "Баннер"
        verbose_name_plural = "Баннеры"

    def __str__(self):
        return self.title_ru