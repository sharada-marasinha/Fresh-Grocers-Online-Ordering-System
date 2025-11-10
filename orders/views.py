from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView
from django.contrib import messages
from django.db import transaction
from products.models import Product
from .models import Order, OrderItem
from .cart import Cart
from .forms import CheckoutForm, CSROrderForm
from .utils import send_order_email, send_order_sms

@login_required
def add_to_cart(request, product_id):
    """Add product to cart"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart = Cart(request)
    
    quantity = int(request.POST.get('quantity', 1))
    
    if product.stock < quantity:
        messages.error(request, 'Not enough stock available.')
        return redirect('products:product_detail', pk=product_id)
    
    cart.add(product=product, quantity=quantity)
    messages.success(request, f'{product.name} added to cart!')
    return redirect('products:product_list')

@login_required
def cart_detail(request):
    """Display cart"""
    cart = Cart(request)
    return render(request, 'orders/cart_detail.html', {'cart': cart})

@login_required
def cart_remove(request, product_id):
    """Remove item from cart"""
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    cart.remove(product)
    messages.success(request, f'{product.name} removed from cart.')
    return redirect('orders:cart_detail')

@login_required
def cart_update(request, product_id):
    """Update cart item quantity"""
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0:
        cart.add(product=product, quantity=quantity, update_quantity=True)
        messages.success(request, 'Cart updated successfully.')
    else:
        cart.remove(product)
        messages.success(request, f'{product.name} removed from cart.')
    
    return redirect('orders:cart_detail')

@login_required
@transaction.atomic
def checkout(request):
    """Checkout and create order"""
    cart = Cart(request)
    
    if len(cart) == 0:
        messages.error(request, 'Your cart is empty.')
        return redirect('products:product_list')
    
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Create order
            order = form.save(commit=False)
            order.customer = request.user
            order.total_amount = cart.get_total_price()
            order.save()
            
            # Create order items
            for item in cart:
                product = item['product']
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=item['quantity'],
                    price=item['price']
                )
                
                # Update stock
                product.stock -= item['quantity']
                product.save()
            
            # Clear cart
            cart.clear()
            
            # Send notifications
            send_order_email(order)
            send_order_sms(order)
            
            messages.success(request, f'Order #{order.id} placed successfully!')
            return redirect('orders:order_detail', pk=order.id)
    else:
        # Pre-fill form with user data
        initial_data = {
            'delivery_address': request.user.address,
            'delivery_phone': request.user.phone,
        }
        form = CheckoutForm(initial=initial_data)
    
    return render(request, 'orders/checkout.html', {'form': form, 'cart': cart})

class OrderListView(LoginRequiredMixin, ListView):
    """List user's orders"""
    model = Order
    template_name = 'orders/order_list.html'
    context_object_name = 'orders'
    paginate_by = 10
    
    def get_queryset(self):
        if self.request.user.is_csr() or self.request.user.is_superuser:
            return Order.objects.all().select_related('customer', 'csr').prefetch_related('items__product')
        return Order.objects.filter(customer=self.request.user).select_related('customer').prefetch_related('items__product')

class OrderDetailView(LoginRequiredMixin, DetailView):
    """Order detail view"""
    model = Order
    template_name = 'orders/order_detail.html'
    context_object_name = 'order'
    
    def get_queryset(self):
        if self.request.user.is_csr() or self.request.user.is_superuser:
            return Order.objects.all().select_related('customer', 'csr').prefetch_related('items__product')
        return Order.objects.filter(customer=self.request.user).select_related('customer').prefetch_related('items__product')

@login_required
def csr_create_order(request):
    """CSR creates order for customer"""
    if not (request.user.is_csr() or request.user.is_superuser):
        messages.error(request, 'Access denied.')
        return redirect('core:home')
    
    if request.method == 'POST':
        form = CSROrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.csr = request.user
            order.total_amount = 0  # Will be updated when items are added
            order.save()
            
            messages.success(request, f'Order #{order.id} created successfully! Now add products.')
            return redirect('orders:order_detail', pk=order.id)
    else:
        form = CSROrderForm()
    
    return render(request, 'orders/csr_create_order.html', {'form': form})
