from django.db import models
import random
import string
from PIL import Image
import os

class Category(models.Model):
    name_ru = models.CharField(max_length=100, verbose_name="Название (RU)")
    name_tk = models.CharField(max_length=100, verbose_name="Название (TK)")
    slug = models.SlugField(unique=True, verbose_name="URL-адрес (слаг)")
    image = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name="Иконка категории")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name_ru # В админке будем видеть русское название
    
class Brand(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self): return self.name


class Product(models.Model):
    GENDER_CHOICES = [
        ('B', 'Мальчик'),
        ('G', 'Девочка'),
        ('U', 'Унисекс'),
    ]

    categories = models.ManyToManyField(Category, related_name='products', verbose_name="Категории")
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Бренд")
    
    name_ru = models.CharField(max_length=200, verbose_name="Название (RU)")
    name_tk = models.CharField(max_length=200, verbose_name="Название (TK)")
    sku = models.CharField(max_length=20, unique=True, blank=True, verbose_name="Артикул")
    
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='U', verbose_name="Пол")
    age_range = models.CharField(max_length=50, blank=True, verbose_name="Возраст (например, 0-6 мес)")
    structure = models.CharField(max_length=200, blank=True, verbose_name="Состав")
    sizes = models.CharField(max_length=100, blank=True, verbose_name="Доступные размеры")
    
    description_ru = models.TextField(verbose_name="Описание (RU)")
    description_tk = models.TextField(verbose_name="Описание (TK)")
    
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    is_discount = models.BooleanField(default=False, verbose_name="Скидка активна")
    discount_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Цена со скидкой")
    discount_percent = models.PositiveIntegerField(blank=True, null=True, verbose_name="Процент скидки")
    
    image = models.ImageField(upload_to='products/', verbose_name="Главное фото")
    available = models.BooleanField(default=True, verbose_name="В наличии")
    created = models.DateTimeField(auto_now_add=True)
    def get_image_webp(self):
        """Возвращает путь к webp версии картинки, если её нет — оригинал"""
        if not self.image:
            return ""
        
        path, ext = os.path.splitext(self.image.path)
        webp_path = path + ".webp"
        webp_url = self.image.url.rsplit('.', 1)[0] + ".webp"

        if not os.path.exists(webp_path):
            img = Image.open(self.image.path)
            img.save(webp_path, "WEBP", quality=75, optimize=True)
            
        return webp_url

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self):
        return self.name_ru

    def save(self, *args, **kwargs):
        # 1. Генерация артикула
        if not self.sku:
            code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
            self.sku = f"AB-{code}"
        self.sku = self.sku.upper()

        # 2. Сохраняем модель
        super().save(*args, **kwargs)

        # 3. Сжатие главного фото
        if self.image:
            img = Image.open(self.image.path)
            if img.height > 600 or img.width > 600:
                img.thumbnail((600, 600), Image.Resampling.LANCZOS)
                img.save(self.image.path, quality=80, optimize=True)
            
            # 4. Генерация WebP версии
            path, ext = os.path.splitext(self.image.path)
            webp_path = path + ".webp"
            if not os.path.exists(webp_path):
                img = Image.open(self.image.path)
                img.save(webp_path, "WEBP", quality=75, optimize=True)

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/gallery/', verbose_name="Дополнительное фото")
    def get_image_webp(self):
        if not self.image: return ""
        path, ext = os.path.splitext(self.image.path)
        webp_url = self.image.url.rsplit('.', 1)[0] + ".webp"
        
        # Если файла .webp еще нет — создаем его
        webp_path = path + ".webp"
        if not os.path.exists(webp_path):
            img = Image.open(self.image.path)
            img.save(webp_path, "WEBP", quality=75)
        return webp_url

    class Meta:
        verbose_name = "Фото товара"
        verbose_name_plural = "Галерея товаров"

    def __str__(self):
        return f"Фото для {self.product.name_ru}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.image:
            img = Image.open(self.image.path)
            if img.height > 1000 or img.width > 1000:
                img.thumbnail((800, 800), Image.Resampling.LANCZOS)
                img.save(self.image.path, quality=80, optimize=True)
            
            # Генерация WebP версии
            path, ext = os.path.splitext(self.image.path)
            webp_path = path + ".webp"
            if not os.path.exists(webp_path):
                img = Image.open(self.image.path)
                img.save(webp_path, "WEBP", quality=75, optimize=True)
