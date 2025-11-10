from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.contrib import messages
from .models import OrderAssignment, DeliveryAgent
from .utils import update_delivery_status

@login_required
def agent_dashboard(request):
    """Delivery agent dashboard"""
    if not (request.user.is_delivery_agent() or request.user.is_superuser):
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    # Get or create delivery agent profile
    agent_profile, created = DeliveryAgent.objects.get_or_create(user=request.user)
    
    # Get assignments
    assignments = OrderAssignment.objects.filter(
        agent=request.user
    ).select_related('order__customer').order_by('-assigned_at')[:10]
    
    # Get statistics
    total_deliveries = OrderAssignment.objects.filter(
        agent=request.user,
        status='completed'
    ).count()
    
    pending_deliveries = OrderAssignment.objects.filter(
        agent=request.user,
        status__in=['assigned', 'accepted', 'out_for_delivery']
    ).count()
    
    context = {
        'agent_profile': agent_profile,
        'assignments': assignments,
        'total_deliveries': total_deliveries,
        'pending_deliveries': pending_deliveries,
    }
    
    return render(request, 'delivery/agent_dashboard.html', context)

class AgentOrderListView(LoginRequiredMixin, ListView):
    """List all assigned orders for delivery agent"""
    model = OrderAssignment
    template_name = 'delivery/agent_orders.html'
    context_object_name = 'assignments'
    paginate_by = 20
    
    def get_queryset(self):
        if not (self.request.user.is_delivery_agent() or self.request.user.is_superuser):
            return OrderAssignment.objects.none()
        
        return OrderAssignment.objects.filter(
            agent=self.request.user
        ).select_related('order__customer').order_by('-assigned_at')

@login_required
def update_order_status(request, assignment_id):
    """Update delivery status"""
    if not (request.user.is_delivery_agent() or request.user.is_superuser):
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    assignment = get_object_or_404(
        OrderAssignment,
        id=assignment_id,
        agent=request.user
    )
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        
        if new_status in dict(OrderAssignment.STATUS_CHOICES):
            update_delivery_status(assignment, new_status)
            messages.success(request, f'Order #{assignment.order.id} status updated to {assignment.get_status_display()}')
        else:
            messages.error(request, 'Invalid status.')
        
        return redirect('delivery:agent_dashboard')
    
    return render(request, 'delivery/update_status.html', {'assignment': assignment})

@login_required
def toggle_availability(request):
    """Toggle agent availability"""
    if not request.user.is_delivery_agent():
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    agent_profile, created = DeliveryAgent.objects.get_or_create(user=request.user)
    agent_profile.is_available = not agent_profile.is_available
    agent_profile.save()
    
    status = 'available' if agent_profile.is_available else 'unavailable'
    messages.success(request, f'You are now {status}.')
    
    return redirect('delivery:agent_dashboard')

@login_required
def csr_assign_agent(request, order_id):
    """CSR manually assigns delivery agent"""
    if not (request.user.is_csr() or request.user.is_superuser):
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    from orders.models import Order
    from .utils import assign_delivery_agent
    
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == 'POST':
        agent_id = request.POST.get('agent_id')
        if agent_id:
            from accounts.models import User
            agent = get_object_or_404(User, id=agent_id, user_type='delivery_agent')
            
            # Check if already assigned
            if hasattr(order, 'assignment'):
                order.assignment.agent = agent
                order.assignment.save()
                messages.success(request, f'Order reassigned to {agent.username}')
            else:
                assign_delivery_agent(order)
                messages.success(request, f'Order assigned to delivery agent')
            
            return redirect('orders:order_detail', pk=order.id)
    
    # Get available agents
    from accounts.models import User
    agents = User.objects.filter(user_type='delivery_agent')
    
    return render(request, 'delivery/csr_assign_agent.html', {
        'order': order,
        'agents': agents
    })
