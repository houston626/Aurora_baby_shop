# Это простая логика для управления корзиной в памяти браузера
def get_cart(request):
    return request.session.get('cart', {})

def add_to_cart(request, product_id, quantity, size):
    cart = get_cart(request)
    # Сохраняем товар: ID будет ключом, а кол-во и размер - значениями
    cart[product_id] = {'quantity': quantity, 'size': size}
    request.session['cart'] = cart
    request.session.modified = True