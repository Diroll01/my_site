
from django import forms
from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm
)
from django.contrib.auth.models import User


class CustomUserCreationForm(UserCreationForm):

    class Meta:
        model = User
        fields = ('username',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].label = 'Имя пользователя'
        self.fields['username'].help_text = ''

        self.fields['password1'].label = 'Пароль'
        self.fields['password1'].help_text = (
            'Пароль должен содержать не менее 8 символов.'
        )

        self.fields['password2'].label = 'Повторите пароль'
        self.fields['password2'].help_text = ''

        self.error_messages['password_mismatch'] = (
            'Введённые пароли не совпадают.'
        )


class CustomAuthenticationForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].label = 'Имя пользователя'
        self.fields['password'].label = 'Пароль'
