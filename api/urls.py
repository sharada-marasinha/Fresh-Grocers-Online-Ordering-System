from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProductViewSet, CategoryViewSet, OrderViewSet,
    DeliveryAgentViewSet, OrderAssignmentViewSet, RatingViewSet
)

router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'orders', OrderViewSet, basename='order')
router.register(r'agents', DeliveryAgentViewSet)
router.register(r'assignments', OrderAssignmentViewSet, basename='assignment')
router.register(r'ratings', RatingViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
