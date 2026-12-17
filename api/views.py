from django.shortcuts import render
from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from catalog.models import Product
from alerts.models import PriceAlert

from api.serializers import ProductSerializer, PriceAlertSerializer
from api.permissions import CanViewPriceAlerts
#Create your views here.



class ProductAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]


class PriceAlertAPIView(ListAPIView):
    serializer_class = PriceAlertSerializer
    permission_classes = [IsAuthenticated, CanViewPriceAlerts]

    def get_queryset(self):
        return PriceAlert.objects.filter(
            owner=self.request.user
        )