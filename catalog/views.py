from django.conf import settings
from django.http import HttpResponseRedirect, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.template.loader import render_to_string
from django.utils import translation

from .models import Category, Product
from .utils import paginate


def set_language(request, lang_code):
    languages = [lang[0] for lang in settings.LANGUAGES]
    next_url = request.META.get('HTTP_REFERER', '/')
    response = HttpResponseRedirect(next_url)

    if lang_code in languages:
        translation.activate(lang_code)
        request.session['_language'] = lang_code
        response.set_cookie(settings.LANGUAGE_COOKIE_NAME, lang_code)
    return response


def product_detail(request, sku):
    product = get_object_or_404(Product, sku=sku)
    gallery = product.images.all()
    return render(request, 'catalog/product_detail.html', {
        'product': product,
        'gallery': gallery,
    })


def category_filter(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(categories=category, available=True)
    page_obj = paginate(request, products, 6)

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        context = {
            'page_obj': page_obj,
            'col_class': 'col-6 col-md-4 col-lg-3 product-card',
        }
        html = render_to_string('partials/product_list.html', context, request=request)
        return JsonResponse({'html': html, 'has_next': page_obj.has_next()})

    return render(request, 'catalog/category_list.html', {
        'category': category,
        'products': products,
        'page_obj': page_obj,
    })


def add_to_cart_view(request, product_id):
    quantity = request.GET.get('qty', 1)
    size = request.GET.get('size', '-')

    cart = request.session.get('cart', {})
    cart[str(product_id)] = {
        'quantity': int(quantity),
        'size': size,
    }

    request.session['cart'] = cart
    request.session.modified = True
    return JsonResponse({'status': 'ok'})


def remove_from_cart_view(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    request.session.modified = True

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'status': 'ok', 'count': len(cart)})

    next_url = request.GET.get('next') or request.META.get('HTTP_REFERER', '/order/')
    return HttpResponseRedirect(next_url)


def clear_cart_view(request):
    request.session['cart'] = {}
    request.session.modified = True

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'status': 'ok', 'count': 0})

    next_url = request.GET.get('next') or request.META.get('HTTP_REFERER', '/order/')
    return HttpResponseRedirect(next_url)


def cart_count_view(request):
    cart = request.session.get('cart', {})
    return JsonResponse({'count': len(cart)})


def order_page_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_sum = 0

    currency_symbol = 'TMT'

    product_ids = [int(p_id) for p_id in cart.keys() if str(p_id).isdigit()]
    products_by_id = {product.id: product for product in Product.objects.filter(id__in=product_ids)}

    for p_id, data in cart.items():
        if not str(p_id).isdigit():
            continue

        product = products_by_id.get(int(p_id))
        if not product:
            continue

        quantity = int(data.get('quantity', 1))
        size = data.get('size', '-')
        price = product.discount_price if product.is_discount else product.price
        item_total = price * quantity

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'size': size,
            'total_price': item_total,
        })
        total_sum += item_total

    return render(request, 'catalog/order_confirm.html', {
        'cart_items': cart_items,
        'total_sum': total_sum,
        'CURRENCY': currency_symbol,
    })
