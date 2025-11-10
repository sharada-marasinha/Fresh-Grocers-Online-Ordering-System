from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Avg
from orders.models import Order
from products.models import Product
from delivery.models import OrderAssignment
from ratings.models import Rating

def home(request):
    """Home page"""
    featured_products = Product.objects.filter(is_active=True)[:8]
    return render(request, 'core/home.html', {'featured_products': featured_products})

def about(request):
    """About page"""
    return render(request, 'core/about.html')

def contact(request):
    """Contact page"""
    return render(request, 'core/contact.html')

@login_required
def dashboard(request):
    """User dashboard - redirects based on user type"""
    user = request.user
    
    if user.is_csr():
        return redirect('core:csr_dashboard')
    elif user.is_delivery_agent():
        return redirect('delivery:agent_dashboard')
    else:
        return customer_dashboard(request)

@login_required
def customer_dashboard(request):
    """Customer dashboard"""
    recent_orders = Order.objects.filter(
        customer=request.user
    ).select_related('assignment__agent').prefetch_related('items__product')[:5]
    
    total_orders = Order.objects.filter(customer=request.user).count()
    pending_orders = Order.objects.filter(
        customer=request.user,
        status__in=['pending', 'assigned', 'out_for_delivery']
    ).count()
    
    context = {
        'recent_orders': recent_orders,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
    }
    
    return render(request, 'core/customer_dashboard.html', context)

@login_required
def csr_dashboard(request):
    """CSR dashboard"""
    if not (request.user.is_csr() or request.user.is_superuser):
        return redirect('core:home')
    
    # Statistics
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status='pending').count()
    completed_orders = Order.objects.filter(status='completed').count()
    total_revenue = Order.objects.filter(status='completed').aggregate(
        total=Sum('total_amount')
    )['total'] or 0
    
    # Recent orders
    recent_orders = Order.objects.select_related(
        'customer', 'csr'
    ).prefetch_related('items__product')[:10]
    
    context = {
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'completed_orders': completed_orders,
        'total_revenue': total_revenue,
        'recent_orders': recent_orders,
    }
    
    return render(request, 'core/csr_dashboard.html', context)
