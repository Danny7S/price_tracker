from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import CustomUser
from django.contrib.auth.forms import AuthenticationForm

class CustomUserCreationForm(UserCreationForm):

    class Meta:
        model = CustomUser

        fields = [
            'username',
            'email',
            'first_name',
            'last_name',
            'city',
            'profile_image',
        ]


class CustomUserEditForm(forms.ModelForm):

    class Meta:
        model = CustomUser

        fields = [
            'username',
            'email',
            'first_name',
            'last_name',
            'city',
            'profile_image',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].disabled = True

class CustomLoginForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter username',
        })

        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter password',
        })
