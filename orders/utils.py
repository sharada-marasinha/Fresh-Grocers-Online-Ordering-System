from django.core.mail import send_mail
from django.conf import settings
from twilio.rest import Client

def send_order_email(order):
    """Send order confirmation email"""
    subject = f'Order Confirmation - Order #{order.id}'
    message = f'''
    Dear {order.customer.first_name},
    
    Your order has been placed successfully!
    
    Order ID: #{order.id}
    Total Amount: ${order.total_amount}
    Delivery Address: {order.delivery_address}
    
    We will notify you once your order is assigned to a delivery agent.
    
    Thank you for shopping with Fresh Grocers!
    '''
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [order.customer.email],
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def send_sms(phone, message):
    """Send SMS using Twilio"""
    if not settings.TWILIO_ACCOUNT_SID or not settings.TWILIO_AUTH_TOKEN:
        print("Twilio credentials not configured")
        return False
    
    try:
        client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            body=message,
            from_=settings.TWILIO_PHONE_NUMBER,
            to=phone
        )
        return True
    except Exception as e:
        print(f"Error sending SMS: {e}")
        return False

def send_order_sms(order):
    """Send order confirmation SMS"""
    message = f"Your order #{order.id} has been placed successfully! Total: ${order.total_amount}. Thank you for shopping with Fresh Grocers!"
    return send_sms(order.delivery_phone, message)
