from django.contrib import admin
from .models import DeliveryAgent, OrderAssignment

@admin.register(DeliveryAgent)
class DeliveryAgentAdmin(admin.ModelAdmin):
    list_display = ['user', 'is_available', 'current_location', 'get_average_rating']
    list_filter = ['is_available']
    search_fields = ['user__username', 'user__email']
    
    def get_average_rating(self, obj):
        return obj.get_average_rating()
    get_average_rating.short_description = 'Avg Rating'

@admin.register(OrderAssignment)
class OrderAssignmentAdmin(admin.ModelAdmin):
    list_display = ['order', 'agent', 'status', 'assigned_at', 'completed_at']
    list_filter = ['status', 'assigned_at']
    search_fields = ['order__id', 'agent__username']
    readonly_fields = ['assigned_at', 'completed_at']
