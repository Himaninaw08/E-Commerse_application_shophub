from rest_framework import serializers
from django.core.exceptions import ValidationError
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source='user.email', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    
    class Meta:
        model = Review
        fields = (
            'id', 'user', 'user_email', 'product', 'product_name',
            'rating', 'comment', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'user', 'created_at', 'updated_at')
    
    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise ValidationError("Rating must be between 1 and 5.")
        return value
    
    def validate(self, attrs):
        user = self.context['request'].user
        product = attrs.get('product')
        
        if product:
            # Check if user has purchased the product
            from apps.orders.models import OrderItem
            has_purchased = OrderItem.objects.filter(
                order__user=user,
                product=product,
                order__status__in=['paid', 'shipped', 'delivered']
            ).exists()
            
            if not has_purchased:
                raise ValidationError("You can only review products you have purchased.")
        
        return attrs


class ReviewCreateSerializer(serializers.ModelSerializer):
    product_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Review
        fields = ('product_id', 'rating', 'comment')
    
    def validate_product_id(self, value):
        from apps.products.models import Product
        try:
            product = Product.objects.get(id=value, is_active=True)
        except Product.DoesNotExist:
            raise ValidationError("Product not found or not available.")
        return value
    
    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise ValidationError("Rating must be between 1 and 5.")
        return value
    
    def validate(self, attrs):
        user = self.context['request'].user
        product_id = attrs.get('product_id')
        
        if product_id:
            # Check if user has purchased the product
            from apps.orders.models import OrderItem
            has_purchased = OrderItem.objects.filter(
                order__user=user,
                product_id=product_id,
                order__status__in=['paid', 'shipped', 'delivered']
            ).exists()
            
            if not has_purchased:
                raise ValidationError("You can only review products you have purchased.")
            
            # Check if review already exists
            if Review.objects.filter(user=user, product_id=product_id).exists():
                raise ValidationError("You have already reviewed this product.")
        
        return attrs
    
    def create(self, validated_data):
        product_id = validated_data.pop('product_id')
        user = self.context['request'].user
        
        return Review.objects.create(
            user=user,
            product_id=product_id,
            **validated_data
        )
