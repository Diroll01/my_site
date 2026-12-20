
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from catalog.models import Product


# Добавление товара в корзину
@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id,
        is_active=True
    )

    cart = request.session.get('cart', {})

    product_id = str(product.id)
    current_quantity = int(cart.get(product_id, 0))

    if product.stock > current_quantity:
        cart[product_id] = current_quantity + 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('product_detail', slug=product.slug)


# Отображение корзины
def cart_detail(request):
    cart = request.session.get('cart', {})

    products = Product.objects.filter(
        id__in=cart.keys(),
        is_active=True
    )

    cart_items = []
    total_price = 0

    for product in products:
        quantity = int(cart.get(str(product.id), 0))

        if quantity <= 0:
            continue

        subtotal = product.price * quantity

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

        total_price += subtotal

    context = {
        'cart_items': cart_items,
        'total_price': total_price,
    }

    return render(request, 'cart/cart.html', context)


# Изменение количества товара
@require_POST
def update_cart(request, product_id):
    cart = request.session.get('cart', {})

    product = get_object_or_404(
        Product,
        id=product_id
    )

    quantity = int(request.POST.get('quantity', 1))

    if quantity <= 0:
        cart.pop(str(product_id), None)

    elif product.is_active:
        cart[str(product_id)] = min(quantity, product.stock)

        if product.stock == 0:
            cart.pop(str(product_id), None)

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_detail')


# Удаление товара из корзины
@require_POST
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})

    cart.pop(str(product_id), None)

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart_detail')
