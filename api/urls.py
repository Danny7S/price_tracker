from django.urls import path

from api.views import ProductAPIView, PriceAlertAPIView


urlpatterns = [
    path('products/', ProductAPIView.as_view(), name='api_products'),
    path('alerts/', PriceAlertAPIView.as_view(), name='api_alerts'),
]