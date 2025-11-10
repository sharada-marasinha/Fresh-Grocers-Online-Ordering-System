from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from products.models import Product, Category
from orders.models import Order
from delivery.models import DeliveryAgent, OrderAssignment
from ratings.models import Rating
from .serializers import (
    ProductSerializer, CategorySerializer, OrderSerializer,
    DeliveryAgentSerializer, OrderAssignmentSerializer, RatingSerializer
)

class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for products"""
    queryset = Product.objects.filter(is_active=True).select_related('category')
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        query = request.query_params.get('q', '')
        products = self.queryset.filter(name__icontains=query)
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for categories"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for orders"""
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_csr() or user.is_superuser:
            return Order.objects.all().select_related('customer').prefetch_related('items__product')
        return Order.objects.filter(customer=user).select_related('customer').prefetch_related('items__product')

class DeliveryAgentViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for delivery agents"""
    queryset = DeliveryAgent.objects.all().select_related('user')
    serializer_class = DeliveryAgentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def available(self, request):
        agents = self.queryset.filter(is_available=True)
        serializer = self.get_serializer(agents, many=True)
        return Response(serializer.data)

class OrderAssignmentViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for order assignments"""
    serializer_class = OrderAssignmentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_delivery_agent():
            return OrderAssignment.objects.filter(agent=user).select_related('order', 'agent')
        elif user.is_csr() or user.is_superuser:
            return OrderAssignment.objects.all().select_related('order', 'agent')
        return OrderAssignment.objects.none()

class RatingViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for ratings"""
    queryset = Rating.objects.all().select_related('customer', 'agent', 'order')
    serializer_class = RatingSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def agent(self, request):
        agent_id = request.query_params.get('agent_id')
        if agent_id:
            ratings = self.queryset.filter(agent_id=agent_id)
            serializer = self.get_serializer(ratings, many=True)
            return Response(serializer.data)
        return Response({'error': 'agent_id parameter required'}, status=400)
