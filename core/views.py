from django.shortcuts import render
from catalog.models import Product, Category


def home(request):
    products = Product.objects.filter(
        is_active=True
    ).select_related('category')[:4]

    categories = Category.objects.all()

    context = {
        'products': products,
        'categories': categories,
    }

    return render(request, 'core/home.html', context)