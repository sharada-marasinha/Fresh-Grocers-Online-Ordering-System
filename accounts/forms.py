from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Field, Row, Column
from .models import User

class CustomerRegistrationForm(UserCreationForm):
    USER_TYPE_CHOICES = (
        ('customer', 'Customer - Shop and order groceries'),
        ('csr', 'Customer Service Representative - Manage orders'),
        ('delivery_agent', 'Delivery Agent - Deliver orders'),
    )
    
    user_type = forms.ChoiceField(
        choices=USER_TYPE_CHOICES,
        widget=forms.RadioSelect,
        initial='customer',
        label='Register as',
        help_text='Select your role'
    )
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15, required=True)
    address = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3}), 
        required=False,
        help_text='Required for customers and delivery agents'
    )
    
    class Meta:
        model = User
        fields = ['user_type', 'username', 'email', 'first_name', 'last_name', 'phone', 'address', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Register', css_class='btn btn-primary'))
    
    def clean_address(self):
        address = self.cleaned_data.get('address')
        user_type = self.cleaned_data.get('user_type')
        
        # Address is required for customers and delivery agents
        if user_type in ['customer', 'delivery_agent'] and not address:
            raise forms.ValidationError('Address is required for customers and delivery agents.')
        
        return address
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.user_type = self.cleaned_data['user_type']
        if commit:
            user.save()
            # Create DeliveryAgent profile if user is a delivery agent
            if user.user_type == 'delivery_agent':
                from delivery.models import DeliveryAgent
                DeliveryAgent.objects.create(user=user, is_available=True)
        return user

class CustomLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Login', css_class='btn btn-primary'))

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'phone', 'address']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Update Profile', css_class='btn btn-primary'))
