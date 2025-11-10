"""
Sample data population script for Fresh Grocers
Run this script to quickly populate the database with test data
Usage: python populate_sample_data.py
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fresh_grocers.settings')
django.setup()

from accounts.models import User
from products.models import Category, Product
from delivery.models import DeliveryAgent

def create_users():
    """Create sample users"""
    print("Creating users...")
    
    # Create customers
    if not User.objects.filter(username='customer1').exists():
        User.objects.create_user(
            username='customer1',
            email='customer1@test.com',
            password='test123',
            user_type='customer',
            first_name='John',
            last_name='Doe',
            phone='+1234567890',
            address='123 Main St, New York, NY 10001'
        )
        print("✓ Created customer1 (password: test123)")
    
    if not User.objects.filter(username='customer2').exists():
        User.objects.create_user(
            username='customer2',
            email='customer2@test.com',
            password='test123',
            user_type='customer',
            first_name='Jane',
            last_name='Smith',
            phone='+1234567891',
            address='456 Oak Ave, Brooklyn, NY 11201'
        )
        print("✓ Created customer2 (password: test123)")
    
    # Create CSR
    if not User.objects.filter(username='csr1').exists():
        User.objects.create_user(
            username='csr1',
            email='csr@test.com',
            password='test123',
            user_type='csr',
            first_name='Sarah',
            last_name='Johnson',
            phone='+1234567892'
        )
        print("✓ Created csr1 (password: test123)")
    
    # Create delivery agents
    if not User.objects.filter(username='agent1').exists():
        agent1 = User.objects.create_user(
            username='agent1',
            email='agent1@test.com',
            password='test123',
            user_type='delivery_agent',
            first_name='Bob',
            last_name='Driver',
            phone='+1234567893',
            address='789 Delivery Lane'
        )
        DeliveryAgent.objects.create(user=agent1, is_available=True)
        print("✓ Created agent1 (password: test123)")
    
    if not User.objects.filter(username='agent2').exists():
        agent2 = User.objects.create_user(
            username='agent2',
            email='agent2@test.com',
            password='test123',
            user_type='delivery_agent',
            first_name='Mike',
            last_name='Courier',
            phone='+1234567894',
            address='321 Express Road'
        )
        DeliveryAgent.objects.create(user=agent2, is_available=True)
        print("✓ Created agent2 (password: test123)")

def create_categories():
    """Create sample categories"""
    print("\nCreating categories...")
    
    categories_data = [
        ('Fruits', 'Fresh fruits delivered daily'),
        ('Vegetables', 'Organic and fresh vegetables'),
        ('Dairy', 'Milk, cheese, and dairy products'),
        ('Bakery', 'Fresh bread and baked goods'),
        ('Beverages', 'Juices, soft drinks, and more'),
        ('Meat & Seafood', 'Fresh meat and seafood'),
    ]
    
    for name, desc in categories_data:
        if not Category.objects.filter(name=name).exists():
            Category.objects.create(name=name, description=desc)
            print(f"✓ Created category: {name}")

def create_products():
    """Create sample products"""
    print("\nCreating products...")
    
    # Get categories
    fruits = Category.objects.get(name='Fruits')
    vegetables = Category.objects.get(name='Vegetables')
    dairy = Category.objects.get(name='Dairy')
    bakery = Category.objects.get(name='Bakery')
    beverages = Category.objects.get(name='Beverages')
    meat = Category.objects.get(name='Meat & Seafood')
    
    products_data = [
        # Fruits
        ('Fresh Apples', fruits, 4.99, 'Crisp and sweet red apples - 1 lb', 100),
        ('Bananas', fruits, 2.49, 'Fresh yellow bananas - 1 bunch', 150),
        ('Strawberries', fruits, 5.99, 'Sweet strawberries - 1 pint', 80),
        ('Oranges', fruits, 3.99, 'Juicy Valencia oranges - 1 lb', 120),
        
        # Vegetables
        ('Organic Carrots', vegetables, 2.99, 'Fresh organic carrots - 1 lb', 90),
        ('Tomatoes', vegetables, 3.49, 'Vine-ripened tomatoes - 1 lb', 100),
        ('Lettuce', vegetables, 2.29, 'Crispy romaine lettuce - 1 head', 75),
        ('Broccoli', vegetables, 3.99, 'Fresh broccoli crowns - 1 lb', 60),
        
        # Dairy
        ('Whole Milk', dairy, 4.29, 'Fresh whole milk - 1 gallon', 50),
        ('Cheddar Cheese', dairy, 6.99, 'Sharp cheddar cheese - 8 oz', 40),
        ('Greek Yogurt', dairy, 5.49, 'Plain Greek yogurt - 32 oz', 45),
        ('Butter', dairy, 4.99, 'Unsalted butter - 1 lb', 55),
        
        # Bakery
        ('Whole Wheat Bread', bakery, 3.49, 'Fresh whole wheat bread loaf', 30),
        ('Croissants', bakery, 5.99, 'Butter croissants - pack of 6', 25),
        ('Bagels', bakery, 4.49, 'Plain bagels - pack of 6', 35),
        
        # Beverages
        ('Orange Juice', beverages, 5.99, 'Fresh-squeezed orange juice - 64 oz', 40),
        ('Sparkling Water', beverages, 3.99, 'Carbonated water - 12 pack', 60),
        
        # Meat & Seafood
        ('Chicken Breast', meat, 8.99, 'Boneless chicken breast - 1 lb', 35),
        ('Ground Beef', meat, 7.99, 'Lean ground beef - 1 lb', 40),
        ('Salmon Fillet', meat, 12.99, 'Fresh Atlantic salmon - 1 lb', 25),
    ]
    
    for name, category, price, desc, stock in products_data:
        if not Product.objects.filter(name=name).exists():
            Product.objects.create(
                name=name,
                category=category,
                price=price,
                description=desc,
                stock=stock,
                is_active=True
            )
            print(f"✓ Created product: {name} (${price})")

def main():
    print("=" * 60)
    print("Fresh Grocers - Sample Data Population")
    print("=" * 60)
    
    try:
        create_users()
        create_categories()
        create_products()
        
        print("\n" + "=" * 60)
        print("✅ Sample data created successfully!")
        print("=" * 60)
        print("\nTest Credentials:")
        print("-" * 60)
        print("Customer Login:")
        print("  Username: customer1 / Password: test123")
        print("  Username: customer2 / Password: test123")
        print("\nCSR Login:")
        print("  Username: csr1 / Password: test123")
        print("\nDelivery Agent Login:")
        print("  Username: agent1 / Password: test123")
        print("  Username: agent2 / Password: test123")
        print("-" * 60)
        print("\nYou can now run: python manage.py runserver")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
