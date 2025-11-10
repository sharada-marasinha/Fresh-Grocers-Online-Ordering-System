from django.urls import path
from . import views

app_name = 'delivery'

urlpatterns = [
    path('agent/dashboard/', views.agent_dashboard, name='agent_dashboard'),
    path('agent/orders/', views.AgentOrderListView.as_view(), name='agent_orders'),
    path('agent/update/<int:assignment_id>/', views.update_order_status, name='update_order_status'),
    path('agent/toggle-availability/', views.toggle_availability, name='toggle_availability'),
    path('csr/assign/<int:order_id>/', views.csr_assign_agent, name='csr_assign_agent'),
]
