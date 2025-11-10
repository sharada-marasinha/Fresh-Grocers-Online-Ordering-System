from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, ListView
from django.contrib import messages
from django.urls import reverse_lazy
from orders.models import Order
from .models import Rating
from .forms import RatingForm

@login_required
def rate_delivery(request, order_id):
    """Customer rates delivery"""
    order = get_object_or_404(
        Order,
        id=order_id,
        customer=request.user,
        status='completed'
    )
    
    # Check if already rated
    if hasattr(order, 'rating'):
        messages.info(request, 'You have already rated this delivery.')
        return redirect('orders:order_detail', pk=order.id)
    
    # Check if order has assignment
    if not hasattr(order, 'assignment'):
        messages.error(request, 'This order was not delivered yet.')
        return redirect('orders:order_detail', pk=order.id)
    
    if request.method == 'POST':
        form = RatingForm(request.POST)
        if form.is_valid():
            rating = form.save(commit=False)
            rating.order = order
            rating.customer = request.user
            rating.agent = order.assignment.agent
            rating.save()
            
            messages.success(request, 'Thank you for your rating!')
            return redirect('orders:order_detail', pk=order.id)
    else:
        form = RatingForm()
    
    context = {
        'form': form,
        'order': order,
        'agent': order.assignment.agent
    }
    
    return render(request, 'ratings/rate_delivery.html', context)

class AgentRatingsView(LoginRequiredMixin, ListView):
    """View agent's ratings"""
    model = Rating
    template_name = 'ratings/agent_ratings.html'
    context_object_name = 'ratings'
    paginate_by = 20
    
    def get_queryset(self):
        from accounts.models import User
        agent_id = self.kwargs.get('agent_id')
        agent = get_object_or_404(User, id=agent_id, user_type='delivery_agent')
        return Rating.objects.filter(agent=agent).select_related('customer', 'order')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from accounts.models import User
        agent = get_object_or_404(User, id=self.kwargs.get('agent_id'))
        context['agent'] = agent
        
        # Calculate average rating
        ratings = context['ratings']
        if ratings:
            context['average_rating'] = round(sum(r.score for r in ratings) / len(ratings), 2)
            context['total_ratings'] = len(ratings)
        else:
            context['average_rating'] = 0
            context['total_ratings'] = 0
        
        return context
