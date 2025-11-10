# Fresh Grocers Online Ordering System

A complete Django-based online grocery ordering system with delivery management, ratings, and multi-user support.

## Features

### User Types
- **Customers**: Browse products, place orders, track deliveries, rate agents
- **CSR (Customer Service Representatives)**: Manage orders, create orders for customers
- **Delivery Agents**: View assigned orders, update delivery status
- **Admin**: Full system management through Django Admin

### Core Functionality
- User authentication with role-based access
- Product catalog with categories and search
- Session-based shopping cart
- Order management system
- Automatic delivery agent assignment
- SMS notifications via Twilio
- Email notifications
- Delivery rating system
- RESTful API endpoints

## Technology Stack

- **Backend**: Django 4.2.7, Python 3.10+
- **Database**: SQLite (default) / MySQL (optional)
- **Frontend**: Django Templates, Bootstrap 5
- **API**: Django REST Framework
- **SMS**: Twilio
- **Forms**: Django Crispy Forms
- **Production Server**: Gunicorn + Nginx
- **Static Files**: WhiteNoise

## Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- MySQL Server (optional - SQLite used by default)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd freshgrocers
```

### Step 2: Create Virtual Environment
```powershell
# Windows PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
```powershell
# Copy example env file
Copy-Item .env.example .env

# Edit .env file with your settings
```

Required environment variables:
- `SECRET_KEY`: Django secret key
- Database settings (optional - using SQLite by default):
  - `MYSQL_DATABASE`: Database name (if using MySQL)
  - `MYSQL_USER`: Database user
  - `MYSQL_PASSWORD`: Database password
  - `MYSQL_HOST`: Database host (localhost)
  - `MYSQL_PORT`: Database port (3306)
- Twilio settings (optional - will print to console if not configured):
  - `TWILIO_ACCOUNT_SID`: Twilio account SID
  - `TWILIO_AUTH_TOKEN`: Twilio auth token
  - `TWILIO_PHONE_NUMBER`: Twilio phone number
- Email settings (optional - will print to console if not configured):
  - `EMAIL_HOST_USER`: Email for sending notifications
  - `EMAIL_HOST_PASSWORD`: Email password

### Step 5: Setup Database

**Using SQLite (Default - Recommended for Development)**
No additional setup needed! Just run migrations:

```powershell
python manage.py makemigrations
python manage.py migrate
```

**Using MySQL (Optional)**
1. Install MySQL Server
2. Create database:
```sql
CREATE DATABASE freshgrocers CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
3. Install MySQL client:
```powershell
pip install mysqlclient
```
4. Uncomment MySQL database configuration in `fresh_grocers/settings.py`
5. Update `.env` with your MySQL credentials
6. Run migrations:
```powershell
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser
```powershell
python manage.py createsuperuser
```

### Step 7: Collect Static Files
```powershell
python manage.py collectstatic
```

### Step 8: Run Development Server
```powershell
python manage.py runserver
```

Visit `http://localhost:8000`

## Project Structure

```
freshgrocers/
├── fresh_grocers/          # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/               # User management
├── products/               # Product catalog
├── orders/                 # Order management & cart
├── delivery/               # Delivery agent management
├── ratings/                # Rating system
├── core/                   # Core app (home, dashboards)
├── api/                    # REST API
├── templates/              # HTML templates
├── static/                 # Static files (CSS, JS, images)
├── media/                  # User-uploaded files
├── manage.py
└── requirements.txt
```

## Usage

### Customer Workflow
1. Register/Login
2. Browse products
3. Add items to cart
4. Checkout with delivery details
5. Receive order confirmation (email + SMS)
6. Track order status
7. Rate delivery after completion

### CSR Workflow
1. Login at `/accounts/csr/login/`
2. View all orders
3. Create orders for customers
4. Manually assign delivery agents
5. Monitor order status

### Delivery Agent Workflow
1. Login at `/accounts/agent/login/`
2. View assigned orders
3. Update delivery status
4. Mark orders as completed

## API Endpoints

All API endpoints are available at `/api/`:

- `GET /api/products/` - List all products
- `GET /api/products/{id}/` - Get product details
- `GET /api/orders/` - List orders (filtered by user)
- `GET /api/agents/` - List delivery agents
- `GET /api/agents/available/` - List available agents
- `GET /api/assignments/` - List order assignments
- `GET /api/ratings/` - List ratings

## Admin Panel

Access Django Admin at `/admin/`

Features:
- User management
- Product & category management
- Order management
- Delivery agent management
- Rating management
- Generate reports

## Deployment (Production)

### 1. Update Settings
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
```

### 2. Use Gunicorn
```bash
gunicorn fresh_grocers.wsgi:application --bind 0.0.0.0:8000
```

### 3. Nginx Configuration
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location /static/ {
        alias /path/to/freshgrocers/staticfiles/;
    }

    location /media/ {
        alias /path/to/freshgrocers/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 4. SSL with Certbot
```bash
certbot --nginx -d yourdomain.com
```

## Testing

Run tests:
```powershell
python manage.py test
```

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## License

This project is licensed under the MIT License.

## Support

For support, email info@freshgrocers.com

## Authors

- Fresh Grocers Development Team

## Acknowledgments

- Django Framework
- Bootstrap
- Twilio
- All open-source contributors
