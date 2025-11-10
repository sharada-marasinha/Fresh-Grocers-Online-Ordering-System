from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    USER_TYPE_CHOICES = (
        ('customer', 'Customer'),
        ('csr', 'Customer Service Representative'),
        ('delivery_agent', 'Delivery Agent'),
    )
    
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='customer')
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'users'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"
    
    def is_customer(self):
        return self.user_type == 'customer'
    
    def is_csr(self):
        return self.user_type == 'csr'
    
    def is_delivery_agent(self):
        return self.user_type == 'delivery_agent'
