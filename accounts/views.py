from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, UpdateView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import User
from .forms import CustomerRegistrationForm, CustomLoginForm, ProfileUpdateForm

class RegisterView(CreateView):
    """Customer registration view"""
    model = User
    form_class = CustomerRegistrationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('accounts:login')
    
    def form_valid(self, form):
        messages.success(self.request, 'Registration successful! Please login.')
        return super().form_valid(form)

def login_view(request):
    """General login view - redirects based on user type"""
    if request.method == 'POST':
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                
                # Redirect based on user type
                if user.is_csr():
                    return redirect('core:csr_dashboard')
                elif user.is_delivery_agent():
                    return redirect('delivery:agent_dashboard')
                else:
                    return redirect('core:dashboard')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = CustomLoginForm()
    
    return render(request, 'accounts/login.html', {'form': form})

def csr_login_view(request):
    """CSR specific login"""
    if request.method == 'POST':
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user.is_csr() or user.is_superuser:
                login(request, user)
                messages.success(request, f'Welcome, {user.username}!')
                return redirect('core:csr_dashboard')
            else:
                messages.error(request, 'Access denied. CSR credentials required.')
    else:
        form = CustomLoginForm()
    
    return render(request, 'accounts/csr_login.html', {'form': form})

def agent_login_view(request):
    """Delivery agent specific login"""
    if request.method == 'POST':
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user.is_delivery_agent() or user.is_superuser:
                login(request, user)
                messages.success(request, f'Welcome, {user.username}!')
                return redirect('delivery:agent_dashboard')
            else:
                messages.error(request, 'Access denied. Delivery agent credentials required.')
    else:
        form = CustomLoginForm()
    
    return render(request, 'accounts/agent_login.html', {'form': form})

def logout_view(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('core:home')

class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    """Profile update view"""
    model = User
    form_class = ProfileUpdateForm
    template_name = 'accounts/profile_update.html'
    success_url = reverse_lazy('core:dashboard')
    
    def get_object(self):
        return self.request.user
    
    def form_valid(self, form):
        messages.success(self.request, 'Profile updated successfully!')
        return super().form_valid(form)
