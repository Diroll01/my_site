from django.contrib.auth.decorators import login_required
from orders.models import Order
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages

from .forms import (
    CustomUserCreationForm,
    CustomAuthenticationForm
)


# Регистрация
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                'Добро пожаловать в NEXORA!'
            )

            return redirect('home')
    else:
        form = CustomUserCreationForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })


# Авторизация
def user_login(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(
                request,
                'Вы успешно вошли в аккаунт!'
            )

            return redirect('home')
    else:
        form = CustomAuthenticationForm()

    return render(request, 'accounts/login.html', {
        'form': form
    })


# Выход из аккаунта
def user_logout(request):
    logout(request)
    return redirect('home')

# Личный кабинет
@login_required
def profile(request):

    orders = Order.objects.filter(
        user=request.user
    ).prefetch_related('items')

    context = {
        'orders': orders,
    }

    return render(
        request,
        'accounts/profile.html',
        context
    )