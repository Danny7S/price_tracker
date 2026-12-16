from django.contrib import admin
from django.contrib import admin
from alerts.models import PriceAlert
# Register your models here.



@admin.register(PriceAlert)
class PriceAlertAdmin(admin.ModelAdmin):
    list_display = (
        'product',
        'owner',
        'target_price',
        'is_triggered',
        'created_at',
    )

    list_filter = ('is_triggered',)

    search_fields = (
        'product__name',
        'owner__username',
    )