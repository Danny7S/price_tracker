
from django.db import models
from django.conf import settings
from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator
from decimal import Decimal

from catalog.models import Product
# Create your models here.

class PriceAlert(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    target_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    is_triggered = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.product.name} is at {self.target_price} currtly'
