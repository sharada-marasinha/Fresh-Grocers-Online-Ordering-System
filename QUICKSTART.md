# Fresh Grocers - Quick Start

## ✅ Installation Complete!

All dependencies have been installed and the database has been set up.

## Next Steps:

### 1. Create a Superuser (Admin Account)
```powershell
python manage.py createsuperuser
```
Follow the prompts to create your admin account.

### 2. Run the Development Server
```powershell
python manage.py runserver
```

### 3. Access the Application

- **Homepage**: http://127.0.0.1:8000
- **Admin Panel**: http://127.0.0.1:8000/admin
- **Products**: http://127.0.0.1:8000/products/
- **API**: http://127.0.0.1:8000/api/

## Creating Test Users

After starting the server, you can create test users:

### Option 1: Via Django Admin
1. Go to http://127.0.0.1:8000/admin
2. Login with your superuser credentials
3. Click on "Users" → "Add User"
4. Fill in the details and select user type (customer, csr, or delivery_agent)

### Option 2: Via Django Shell
```powershell
python manage.py shell
```

Then run:
```python
from accounts.models import User

# Create a Customer
User.objects.create_user(
    username='customer1',
    email='customer@test.com',
    password='test123',
    user_type='customer',
    first_name='John',
    last_name='Doe',
    phone='+1234567890',
    address='123 Main St'
)

# Create a CSR
User.objects.create_user(
    username='csr1',
    email='csr@test.com',
    password='test123',
    user_type='csr',
    first_name='Jane',
    last_name='Smith',
    phone='+1234567891'
)

# Create a Delivery Agent
User.objects.create_user(
    username='agent1',
    email='agent@test.com',
    password='test123',
    user_type='delivery_agent',
    first_name='Bob',
    last_name='Driver',
    phone='+1234567892'
)
```

## Adding Sample Products

### Via Admin Panel
1. Go to http://127.0.0.1:8000/admin
2. Add Categories (e.g., Fruits, Vegetables, Dairy)
3. Add Products with prices and stock

### Via Django Shell
```python
from products.models import Category, Product

# Create Categories
fruits = Category.objects.create(name='Fruits', description='Fresh fruits')
vegetables = Category.objects.create(name='Vegetables', description='Fresh vegetables')

# Create Products
Product.objects.create(
    name='Fresh Apples',
    category=fruits,
    price=4.99,
    stock=100,
    description='Fresh red apples',
    is_active=True
)

Product.objects.create(
    name='Organic Carrots',
    category=vegetables,
    price=2.99,
    stock=50,
    description='Fresh organic carrots',
    is_active=True
)
```

## Testing Different User Types

### Customer Login
- URL: http://127.0.0.1:8000/accounts/login/
- Can browse products, add to cart, place orders

### CSR Login
- URL: http://127.0.0.1:8000/accounts/csr/login/
- Can view all orders, create orders for customers

### Delivery Agent Login
- URL: http://127.0.0.1:8000/accounts/agent/login/
- Can view assigned orders, update delivery status

## Features to Test

1. **Register as Customer** → Browse products → Add to cart → Checkout
2. **Login as CSR** → Create order for customer → Assign delivery agent
3. **Login as Agent** → View assigned orders → Update status to "Out for Delivery" → Mark as "Completed"
4. **Customer** → Rate completed delivery

## Notes

- **SMS/Email**: Currently configured to print to console (no Twilio/SMTP setup needed)
- **Database**: Using SQLite (db.sqlite3) - no MySQL installation required
- **Static Files**: Already collected and ready to use

## Troubleshooting

If you encounter any issues:

1. Make sure virtual environment is activated:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

2. Check if migrations are applied:
   ```powershell
   python manage.py showmigrations
   ```

3. Check for errors:
   ```powershell
   python manage.py check
   ```

## Happy Testing! 🎉

For more details, see:
- README.md - Complete documentation
- SETUP_GUIDE.md - Detailed setup instructions
- DEPLOYMENT_CHECKLIST.md - Production deployment guide
