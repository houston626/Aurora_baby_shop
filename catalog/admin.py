from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Category, Product, ProductImage, Brand # Добавили Brand

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3
    readonly_fields = ['get_image']

    def get_image(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="100" />')
        return "Нет фото"

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # 1. Поля, которые можно только смотреть (внутри карточки)
    readonly_fields = ['get_image_preview'] 
    
    # 2. Поля в общем списке (тут используем get_image_list)
    list_display = ['get_image_list', 'name_ru', 'sku', 'price', 'discount_price', 'available']
    list_display_links = ['get_image_list', 'name_ru']
    
    inlines = [ProductImageInline]
    list_filter = ['categories', 'brand', 'gender', 'available', 'is_discount']
    search_fields = ['name_ru', 'sku']

    # Функция для списка (маленькая)
    def get_image_list(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="50" height="50" style="object-fit:cover;" />')
        return "Нет фото"
    get_image_list.short_description = "Фото"

    # Функция для карточки (большая)
    def get_image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="300" />')
        return "Нет фото"
    get_image_preview.short_description = "Предпросмотр главного фото"

    class Media:
        js = ('admin/js/discount_calc.js',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name_ru',)}
    list_display = ['get_image', 'name_ru', 'slug']

    def get_image(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="30" height="30" />')
        return "Нет фото"
    get_image.short_description = "Иконка"

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name']