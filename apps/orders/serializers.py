from rest_framework import serializers
from django.db import transaction
from .models import Order, OrderItem
from apps.products.serializers import ProductSerializer


class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ('id', 'product', 'quantity', 'price', 'total_price')
        read_only_fields = ('id', 'price', 'total_price')


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = Order
        fields = (
            'id', 'user', 'user_email', 'order_number', 'status', 'total_amount',
            'shipping_address', 'items', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'user', 'order_number', 'total_amount', 'created_at', 'updated_at')


class CreateOrderSerializer(serializers.Serializer):
    shipping_address = serializers.CharField(max_length=500)
    
    def validate_shipping_address(self, value):
        if not value.strip():
            raise serializers.ValidationError("Shipping address is required.")
        return value
    
    def create(self, validated_data):
        user = self.context['request'].user
        shipping_address = validated_data['shipping_address']
        
        with transaction.atomic():
            from apps.cart.models import CartItem
            cart_items = CartItem.objects.filter(user=user).select_related('product')
            
            if not cart_items.exists():
                raise serializers.ValidationError("Cart is empty.")
            
            # Check stock availability
            for cart_item in cart_items:
                if not cart_item.is_available:
                    raise serializers.ValidationError(
                        f"Product '{cart_item.product.name}' is not available in the requested quantity."
                    )
            
            # Create order
            total_amount = sum(item.total_price for item in cart_items)
            order = Order.objects.create(
                user=user,
                total_amount=total_amount,
                shipping_address=shipping_address
            )
            
            # Create order items and update stock
            order_items = []
            for cart_item in cart_items:
                order_item = OrderItem.objects.create(
                    order=order,
                    product=cart_item.product,
                    quantity=cart_item.quantity,
                    price=cart_item.product.price
                )
                order_items.append(order_item)
                
                # Update product stock
                product = cart_item.product
                product.stock -= cart_item.quantity
                product.save()
            
            # Clear cart
            cart_items.delete()
            
            return order


class UpdateOrderStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ('status',)
    
    def validate_status(self, value):
        valid_statuses = [choice[0] for choice in Order.STATUS_CHOICES]
        if value not in valid_statuses:
            raise serializers.ValidationError(f"Invalid status. Must be one of: {valid_statuses}")
        return value
