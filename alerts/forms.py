from django import forms

from alerts.models import PriceAlert


class PriceAlertForm(forms.ModelForm):
    class Meta:
        model = PriceAlert
        fields = (
            'product',
            'target_price',
        )