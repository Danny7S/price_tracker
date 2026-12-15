from django.conf import settings
from django.db import models
from django.core.validators import MinLengthValidator

from catalog.models import Product


class Watchlist(models.Model):
    name = models.CharField(
        max_length=100,
        validators=[
            MinLengthValidator(3),
        ],
    )

    owner = models.ForeignKey(
        to=settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='watchlists',
    )

    products = models.ManyToManyField(
        to=Product,
        related_name='watchlists',
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name