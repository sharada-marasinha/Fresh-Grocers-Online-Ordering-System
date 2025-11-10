from django.contrib import admin
from .models import Rating

@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ['order', 'customer', 'agent', 'score', 'created_at']
    list_filter = ['score', 'created_at']
    search_fields = ['order__id', 'customer__username', 'agent__username']
    readonly_fields = ['created_at']
