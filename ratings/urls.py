from django.urls import path
from . import views

app_name = 'ratings'

urlpatterns = [
    path('rate/<int:order_id>/', views.rate_delivery, name='rate_delivery'),
    path('agent/<int:agent_id>/', views.AgentRatingsView.as_view(), name='agent_ratings'),
]
