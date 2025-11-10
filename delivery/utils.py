from .models import DeliveryAgent, OrderAssignment
from orders.utils import send_sms
from django.utils import timezone

def assign_delivery_agent(order):
    """
    Assign nearest available delivery agent to order
    If no agent available, order goes to queue
    """
    # Get available agents
    available_agents = DeliveryAgent.objects.filter(is_available=True)
    
    if not available_agents.exists():
        print(f"No available agents for order #{order.id}. Order placed in queue.")
        return None
    
    # Select first available agent (can be enhanced with distance calculation)
    agent_profile = available_agents.first()
    agent = agent_profile.user
    
    # Create assignment
    assignment = OrderAssignment.objects.create(
        order=order,
        agent=agent,
        status='assigned'
    )
    
    # Update order status
    order.status = 'assigned'
    order.save()
    
    # Send SMS to customer
    message = f"Your order #{order.id} is assigned to {agent.get_full_name() or agent.username} ({agent.phone}). Track your order!"
    send_sms(order.delivery_phone, message)
    
    # Send SMS to agent
    agent_message = f"New delivery assigned! Order #{order.id}. Delivery to: {order.delivery_address}. Customer: {order.delivery_phone}"
    send_sms(agent.phone, agent_message)
    
    return assignment

def update_delivery_status(assignment, new_status):
    """Update delivery status and notify customer"""
    assignment.status = new_status
    
    if new_status == 'completed':
        assignment.completed_at = timezone.now()
        assignment.order.status = 'completed'
        
        # Send completion SMS to customer
        message = f"Your order #{assignment.order.id} has been delivered successfully! Please rate your delivery experience."
        send_sms(assignment.order.delivery_phone, message)
    elif new_status == 'out_for_delivery':
        assignment.order.status = 'out_for_delivery'
        
        # Send SMS to customer
        message = f"Your order #{assignment.order.id} is out for delivery! Delivery agent {assignment.agent.username} is on the way."
        send_sms(assignment.order.delivery_phone, message)
    
    assignment.save()
    assignment.order.save()
    
    return assignment
