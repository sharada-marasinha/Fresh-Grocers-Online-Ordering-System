from rest_framework import serializers
from products.models import Product, Category
from orders.models import Order, OrderItem
from delivery.models import DeliveryAgent, OrderAssignment
from ratings.models import Rating
from accounts.models import User

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'category', 'price', 'description', 'stock', 'image', 'is_in_stock']

class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'quantity', 'price', 'get_subtotal']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    customer_name = serializers.CharField(source='customer.username', read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'customer', 'customer_name', 'total_amount', 'status',
            'delivery_address', 'delivery_phone', 'notes', 'created_at', 'items'
        ]

class DeliveryAgentSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    phone = serializers.CharField(source='user.phone', read_only=True)
    average_rating = serializers.SerializerMethodField()
    
    class Meta:
        model = DeliveryAgent
        fields = ['id', 'username', 'phone', 'is_available', 'current_location', 'average_rating']
    
    def get_average_rating(self, obj):
        return obj.get_average_rating()

class OrderAssignmentSerializer(serializers.ModelSerializer):
    order = OrderSerializer(read_only=True)
    agent_name = serializers.CharField(source='agent.username', read_only=True)
    
    class Meta:
        model = OrderAssignment
        fields = ['id', 'order', 'agent', 'agent_name', 'assigned_at', 'status', 'completed_at']

class RatingSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.username', read_only=True)
    agent_name = serializers.CharField(source='agent.username', read_only=True)
    
    class Meta:
        model = Rating
        fields = ['id', 'order', 'customer', 'customer_name', 'agent', 'agent_name', 'score', 'comment', 'created_at']
