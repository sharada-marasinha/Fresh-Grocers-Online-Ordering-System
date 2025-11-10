# Fresh Grocers - Quick Start Guide

## Initial Setup Steps

### 1. Database Setup
**Using SQLite (Default - No installation needed)**
The project is configured to use SQLite by default, which requires no additional database installation.

**Optional: Using MySQL**
If you prefer MySQL:
1. Download and install MySQL Server from https://dev.mysql.com/downloads/mysql/
2. Create database:
```sql
CREATE DATABASE freshgrocers CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
3. Uncomment MySQL configuration in `fresh_grocers/settings.py`
4. Install MySQL client: `pip install mysqlclient`

### 2. Set Up Python Environment
```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment
```powershell
# Copy .env.example to .env
Copy-Item .env.example .env

# Edit .env with your settings
# Use notepad or any text editor
notepad .env
```

**Required configurations in .env:**
- SECRET_KEY=your-secret-key-here (generate a random string)
- DEBUG=True (for development)
- TWILIO credentials (optional - SMS will print to console if not configured)
- EMAIL credentials (optional - emails will print to console if not configured)

**Note:** For quick testing, you can use the default .env.example values. The system will work without Twilio/Email configured.

### 4. Run Migrations
```powershell
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin)
```powershell
python manage.py createsuperuser
# Follow prompts to create admin account
```

### 6. Create .env file
```powershell
# If you haven't already
Copy-Item .env.example .env
```

### 7. Collect Static Files
```powershell
python manage.py collectstatic --noinput
```

### 8. Run Development Server
```powershell
python manage.py runserver
```

Visit: http://127.0.0.1:8000

## Creating Test Users

### Via Django Admin (http://127.0.0.1:8000/admin)

1. Login with superuser credentials
2. Go to Users section
3. Add new users with different user types:
   - Customer (user_type: customer)
   - CSR (user_type: csr)
   - Delivery Agent (user_type: delivery_agent)

### Via Django Shell
```powershell
python manage.py shell
```

```python
from accounts.models import User

# Create Customer
customer = User.objects.create_user(
    username='customer1',
    email='customer@test.com',
    password='test123',
    user_type='customer',
    first_name='John',
    last_name='Doe',
    phone='+1234567890',
    address='123 Main St, City'
)

# Create CSR
csr = User.objects.create_user(
    username='csr1',
    email='csr@test.com',
    password='test123',
    user_type='csr',
    first_name='Jane',
    last_name='Smith',
    phone='+1234567891'
)

# Create Delivery Agent
agent = User.objects.create_user(
    username='agent1',
    email='agent@test.com',
    password='test123',
    user_type='delivery_agent',
    first_name='Bob',
    last_name='Driver',
    phone='+1234567892',
    address='456 Delivery Lane'
)
```

## Adding Sample Products

### Via Django Admin
1. Login to admin panel
2. Add Categories (e.g., Fruits, Vegetables, Dairy)
3. Add Products with:
   - Name
   - Category
   - Price
   - Stock
   - Description
   - Image (optional)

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

## Testing the System

### 1. Customer Flow
- Register at: http://127.0.0.1:8000/accounts/register/
- Browse products: http://127.0.0.1:8000/products/
- Add to cart
- Checkout
- View orders

### 2. CSR Flow
- Login at: http://127.0.0.1:8000/accounts/csr/login/
- View CSR dashboard
- Create orders for customers
- View all orders

### 3. Delivery Agent Flow
- Login at: http://127.0.0.1:8000/accounts/agent/login/
- View assigned orders
- Update delivery status

### 4. Admin Flow
- Login at: http://127.0.0.1:8000/admin/
- Manage all system entities

## API Testing

### Using Browser
- http://127.0.0.1:8000/api/products/
- http://127.0.0.1:8000/api/categories/
- http://127.0.0.1:8000/api/orders/

### Using cURL or Postman
```bash
# Get products
curl http://127.0.0.1:8000/api/products/

# Get available agents
curl http://127.0.0.1:8000/api/agents/available/
```

## Common Issues & Solutions

### Issue: MySQL connection error
**Solution**: Check if MySQL service is running, verify credentials in .env

### Issue: Static files not loading
**Solution**: Run `python manage.py collectstatic`

### Issue: Twilio SMS not sending
**Solution**: Verify Twilio credentials in .env or disable for testing

### Issue: Permission denied errors
**Solution**: Check file permissions, run as administrator if needed

## Next Steps

1. Configure Twilio for SMS (optional)
2. Configure email settings for notifications
3. Add more products and categories
4. Customize templates and styling
5. Set up for production deployment

## Support

For issues or questions:
- Check README.md
- Review Django documentation
- Contact: info@freshgrocers.com
