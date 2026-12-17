from rest_framework import serializers

from catalog.models import Product
from alerts.models import PriceAlert


class ProductSerializer(serializers.ModelSerializer):
    category = serializers.StringRelatedField(many=True)

    class Meta:
        model = Product
        fields = (
            'id',
            'name',
            'brand',
            'description',
            'category',
            'image',
        )


class PriceAlertSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(
        source='product.name',
        read_only=True,
    )

    class Meta:
        model = PriceAlert
        fields = (
            'id',
            'product',
            'product_name',
            'target_price',
            'is_triggered',
            'created_at',
        )