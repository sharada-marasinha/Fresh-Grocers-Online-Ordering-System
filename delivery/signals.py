from django.db.models.signals import post_save
from django.dispatch import receiver
from orders.models import Order
from .models import OrderAssignment, DeliveryAgent
from .utils import assign_delivery_agent

@receiver(post_save, sender=Order)
def auto_assign_delivery_agent(sender, instance, created, **kwargs):
    """Automatically assign delivery agent when order is created"""
    if created and instance.status == 'pending':
        assign_delivery_agent(instance)
