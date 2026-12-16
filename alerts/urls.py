from django.urls import path

from alerts.views import (
    PriceAlertListView,
    PriceAlertCreateView,
    PriceAlertEditView,
    PriceAlertDeleteView,
)

urlpatterns = [
    path('', PriceAlertListView.as_view(), name='alert_list'),
    path('add/', PriceAlertCreateView.as_view(), name='alert_create'),
    path('<int:pk>/edit/', PriceAlertEditView.as_view(), name='alert_edit'),
    path('<int:pk>/delete/', PriceAlertDeleteView.as_view(), name='alert_delete'),
]