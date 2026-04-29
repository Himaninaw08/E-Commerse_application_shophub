from rest_framework import serializers
from .models import Category, Product


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'description', 'created_at')
        read_only_fields = ('created_at',)


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Product
        fields = (
            'id', 'name', 'description', 'price', 'stock', 'category', 'category_name',
            'image', 'is_active', 'is_in_stock', 'created_at', 'updated_at'
        )
        read_only_fields = ('created_at', 'updated_at', 'is_in_stock')


class ProductDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    
    class Meta:
        model = Product
        fields = (
            'id', 'name', 'description', 'price', 'stock', 'category',
            'image', 'is_active', 'is_in_stock', 'created_at', 'updated_at'
        )
        read_only_fields = ('created_at', 'updated_at', 'is_in_stock')
