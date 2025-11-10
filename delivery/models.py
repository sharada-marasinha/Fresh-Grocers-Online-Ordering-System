from django.db import models
from django.conf import settings
from orders.models import Order

class DeliveryAgent(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'user_type': 'delivery_agent'},
        related_name='delivery_profile'
    )
    is_available = models.BooleanField(default=True)
    current_location = models.CharField(max_length=255, blank=True)
    
    class Meta:
        db_table = 'delivery_agents'
    
    def __str__(self):
        return f"{self.user.username} - {'Available' if self.is_available else 'Unavailable'}"
    
    def get_average_rating(self):
        from ratings.models import Rating
        ratings = Rating.objects.filter(agent=self.user)
        if ratings.exists():
            return round(sum(r.score for r in ratings) / ratings.count(), 2)
        return 0

class OrderAssignment(models.Model):
    STATUS_CHOICES = (
        ('assigned', 'Assigned'),
        ('accepted', 'Accepted'),
        ('out_for_delivery', 'Out for Delivery'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    )
    
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='assignment')
    agent = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'user_type': 'delivery_agent'},
        related_name='assignments'
    )
    assigned_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='assigned')
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'order_assignments'
        ordering = ['-assigned_at']
    
    def __str__(self):
        return f"Order #{self.order.id} -> {self.agent.username}"
