from rest_framework import serializers
from django.core.exceptions import ValidationError
from .models import CartItem
from apps.products.serializers import ProductSerializer


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    is_available = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = CartItem
        fields = (
            'id', 'user', 'product', 'product_id', 'quantity',
            'total_price', 'is_available', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'user', 'total_price', 'is_available', 'created_at', 'updated_at')
    
    def validate_product_id(self, value):
        from apps.products.models import Product
        try:
            product = Product.objects.get(id=value, is_active=True)
        except Product.DoesNotExist:
            raise ValidationError("Product not found or not available.")
        return value
    
    def validate_quantity(self, value):
        if value <= 0:
            raise ValidationError("Quantity must be greater than 0.")
        return value
    
    def validate(self, attrs):
        product_id = attrs.get('product_id')
        quantity = attrs.get('quantity')
        
        if product_id and quantity:
            from apps.products.models import Product
            product = Product.objects.get(id=product_id)
            if product.stock < quantity:
                raise ValidationError(f"Only {product.stock} items available in stock.")
        
        return attrs


class CartItemCreateSerializer(serializers.ModelSerializer):
    product_id = serializers.IntegerField()
    
    class Meta:
        model = CartItem
        fields = ('product_id', 'quantity')
    
    def validate_product_id(self, value):
        from apps.products.models import Product
        try:
            product = Product.objects.get(id=value, is_active=True)
        except Product.DoesNotExist:
            raise ValidationError("Product not found or not available.")
        return value
    
    def validate_quantity(self, value):
        if value <= 0:
            raise ValidationError("Quantity must be greater than 0.")
        return value
