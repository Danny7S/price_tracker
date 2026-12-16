from django.db.models import Exists, OuterRef
from alerts.models import PriceAlert
from prices.models import StorePrice


async def check_price_alerts():
    matching_prices = StorePrice.objects.filter(
        product_id=OuterRef('product_id'),
        price__lte=OuterRef('target_price'),
    )

    updated_alerts = await PriceAlert.objects.filter(
        is_triggered=False,
    ).filter(
        Exists(matching_prices)
    ).aupdate(
        is_triggered=True,
    )

    return updated_alerts