from django.shortcuts import render, get_object_or_404
from django.shortcuts import render
from django.db.models import Q

from .models import Product, Category


def catalog(request):
    products = Product.objects.filter(
        is_active=True
    ).select_related('category')

    # Поиск товаров
    search_query = request.GET.get('q', '').strip()

    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(category__name__icontains=search_query) |
            Q(record_details__artist__icontains=search_query) |
            Q(record_details__album_title__icontains=search_query)
        ).distinct()

    # Фильтрация по категории
    category_slug = request.GET.get('category', '')

    if category_slug:
        products = products.filter(
            category__slug=category_slug
        )

    # Сортировка
    sort = request.GET.get('sort', 'default')

    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'name':
        products = products.order_by('name')

    categories = Category.objects.all()

    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_slug,
        'selected_sort': sort,
    }

    return render(request, 'catalog/catalog.html', context)
def product_detail(request, slug):
    product = get_object_or_404(
        Product,
        slug=slug,
        is_active=True
    )

    return render(
        request,
        'catalog/product_detail.html',
        {'product': product}
    )