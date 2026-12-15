from django import forms

from watchlist.models import Watchlist


class WatchlistForm(forms.ModelForm):

    class Meta:
        model = Watchlist
        fields = ['name', 'products']

        labels = {
            'name': 'Watchlist Name',
            'products': 'Products',
        }

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter watchlist name',
            }),
            'products': forms.SelectMultiple(attrs={
                'class': 'form-select',
            }),
        }

        help_texts = {
            'products': 'Select the products you want to track.',
        }