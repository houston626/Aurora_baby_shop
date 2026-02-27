from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import render
from .models import Banner
from catalog.models import Product, Category


def index(request):
    banners = Banner.objects.filter(active=True)
    categories = Category.objects.all()

    products = Product.objects.filter(
        is_discount=True,
        available=True
    )

    paginator = Paginator(products, 8)  # 8 товаров на страницу
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    # Если нажали "Показать ещё" (AJAX запрос)
    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        product_html = ""
        for product in page_obj:
            product_html += f"""
            <div class="col product-card">
                <div class="card h-100 shadow-sm border-0 position-relative">
                    {"<span class='position-absolute top-0 start-0 badge bg-danger m-2'>-" + str(product.discount_percent) + "%</span>" if product.is_discount else ""}
                    <a href="/catalog/{product.sku}/">
                        <img src="{product.image.url}" class="card-img-top"
                             loading="lazy"
                             style="height:200px; object-fit:cover;">
                    </a>
                    <div class="card-body p-2">
                        <h6 class="card-title text-truncate">{product.name_ru}</h6>
                        <span class="fw-bold text-primary">{product.price}</span>
                    </div>
                </div>
            </div>
            """

        return JsonResponse({
            "html": product_html,
            "has_next": page_obj.has_next()
        })

    return render(request, 'home/index.html', {
        'banners': banners,
        'categories': categories,
        'page_obj': page_obj,
    })

def add_to_cart_view(request, product_id):
    # Получаем данные из запроса
    quantity = request.GET.get('qty', 1)
    size = request.GET.get('size', '-')
    
    # Берем корзину из сессии (если её нет, создаем пустой словарь)
    cart = request.session.get('cart', {})
    
    # Сохраняем/обновляем товар в корзине
    cart[str(product_id)] = {
        'quantity': int(quantity),
        'size': size
    }
    
    request.session['cart'] = cart
    request.session.modified = True # Обязательно, чтобы Django сохранил изменения
    return JsonResponse({'status': 'ok'})

def cart_count_view(request):
    cart = request.session.get('cart', {})
    # Считаем количество уникальных товаров (или сумму всех штук)
    return JsonResponse({'count': len(cart)})

def order_page_view(request):
    # Пока просто пустая страница, на следующем этапе наполним
    return render(request, 'catalog/order_confirm.html')

def about(request):
    return render(request, 'home/about.html')