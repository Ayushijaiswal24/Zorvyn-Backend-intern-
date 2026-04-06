import os
import django
import sys

# Add the project directory to the Python path
sys.path.append(r'e:\Zorvyn')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'finance_backend.settings')

# Setup Django
django.setup()

from users.models import User
from finance.models import Transaction
from django.contrib.auth.hashers import make_password

def create_sample_data():
    # Create admin user
    admin, created = User.objects.get_or_create(
        email='admin@example.com',
        defaults={
            'name': 'Admin User',
            'role': 'ADMIN',
            'password': make_password('admin123'),
            'is_active': True
        }
    )
    if created:
        print("Created admin user")

    # Create analyst user
    analyst, created = User.objects.get_or_create(
        email='analyst@example.com',
        defaults={
            'name': 'Analyst User',
            'role': 'ANALYST',
            'password': make_password('analyst123'),
            'is_active': True
        }
    )
    if created:
        print("Created analyst user")

    # Create viewer user
    viewer, created = User.objects.get_or_create(
        email='viewer@example.com',
        defaults={
            'name': 'Viewer User',
            'role': 'VIEWER',
            'password': make_password('viewer123'),
            'is_active': True
        }
    )
    if created:
        print("Created viewer user")

    # Create sample transactions for admin
    transactions_data = [
        {'amount': 5000.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-01-15', 'notes': 'Monthly salary'},
        {'amount': 1500.00, 'type': 'INCOME', 'category': 'Freelance', 'date': '2024-01-20', 'notes': 'Project payment'},
        {'amount': 800.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-01-01', 'notes': 'Monthly rent'},
        {'amount': 200.00, 'type': 'EXPENSE', 'category': 'Utilities', 'date': '2024-01-05', 'notes': 'Electricity bill'},
        {'amount': 150.00, 'type': 'EXPENSE', 'category': 'Food', 'date': '2024-01-10', 'notes': 'Groceries'},
        {'amount': 300.00, 'type': 'EXPENSE', 'category': 'Transportation', 'date': '2024-01-12', 'notes': 'Gas and maintenance'},
    ]

    for tx_data in transactions_data:
        Transaction.objects.get_or_create(
            user=admin,
            amount=tx_data['amount'],
            type=tx_data['type'],
            category=tx_data['category'],
            date=tx_data['date'],
            defaults={'notes': tx_data['notes']}
        )

    print("Sample data created successfully!")
    print("Admin user: admin@example.com / admin123")
    print("Analyst user: analyst@example.com / analyst123")
    print("Viewer user: viewer@example.com / viewer123")

if __name__ == '__main__':
    create_sample_data()