
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from django.contrib.auth.decorators import login_required
from catalog.models import Product
from .models import Order, OrderItem



def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        messages.error(request, 'Ваша корзина пуста.')
        return redirect('cart_detail')

    cart_items = []
    total_price = 0

    # Получаем товары для отображения
    for product_id, quantity in cart.items():
        product = Product.objects.filter(
            id=product_id,
            is_active=True
        ).first()

        if product:
            quantity = int(quantity)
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

    if request.method == 'POST':

        customer_name = request.POST.get('customer_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        comment = request.POST.get('comment', '').strip()

        if not all([customer_name, email, phone, address]):
            messages.error(request, 'Заполните все обязательные поля.')
            return render(request, 'orders/checkout.html', context)

        try:
            with transaction.atomic():

                products = []

                for product_id, quantity in cart.items():
                    product = Product.objects.select_for_update().get(
                        id=product_id,
                        is_active=True
                    )

                    quantity = int(quantity)

                    if quantity <= 0 or product.stock < quantity:
                        raise ValueError('Недостаточно товара на складе.')

                    products.append((product, quantity))

                total_price = sum(
                    product.price * quantity
                    for product, quantity in products
                )

                order = Order.objects.create(
                    user=(
                        request.user
                        if request.user.is_authenticated
                        else None
                    ),
                    customer_name=customer_name,
                    email=email,
                    phone=phone,
                    address=address,
                    comment=comment,
                    total_price=total_price
                )

                for product, quantity in products:
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        product_name=product.name,
                        price=product.price,
                        quantity=quantity
                    )

                    product.stock -= quantity
                    product.save(update_fields=['stock'])

                request.session['cart'] = {}
                request.session['last_order_id'] = order.id
                request.session.modified = True

                return redirect('order_success', order_id=order.id)

        except (Product.DoesNotExist, ValueError):
            messages.error(
                request,
                'Некоторые товары закончились или недоступны.'
            )
            return redirect('cart_detail')

    return render(request, 'orders/checkout.html', context)



def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    return render(
        request,
        'orders/success.html',
        {'order': order}
    )

# Подробная информация о заказе
@login_required
def order_detail(request, order_id):

    order = get_object_or_404(
        Order.objects.prefetch_related('items'),
        id=order_id,
        user=request.user
    )

    return render(
        request,
        'orders/detail.html',
        {'order': order}
    )