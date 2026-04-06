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

def clear_existing_data():
    """Clear all existing users and transactions"""
    print("Clearing existing data...")
    Transaction.objects.all().delete()
    User.objects.all().delete()
    print("All data cleared!")

def create_your_custom_data():
    """Edit this function to create your own data"""

    print("Creating your custom data...")

    # ===== ASSESSMENT DATA - EDIT YOUR USERS HERE =====
    # Professional finance dashboard users

    users_data = [
        {
            'email': 'john.doe@company.com',     # Finance Manager (Admin)
            'name': 'John Doe',
            'role': 'ADMIN',
            'password': 'admin123'
        },
        {
            'email': 'sarah.smith@company.com',  # Financial Analyst
            'name': 'Sarah Smith',
            'role': 'ANALYST',
            'password': 'analyst123'
        },
        {
            'email': 'mike.johnson@company.com', # Department Head
            'name': 'Mike Johnson',
            'role': 'ANALYST',
            'password': 'analyst456'
        },
        {
            'email': 'emily.brown@company.com',  # Team Lead
            'name': 'Emily Brown',
            'role': 'VIEWER',
            'password': 'viewer123'
        },
        {
            'email': 'david.wilson@company.com', # Junior Analyst
            'name': 'David Wilson',
            'role': 'VIEWER',
            'password': 'viewer456'
        }
    ]

    # Create users
    users = []
    for user_data in users_data:
        user = User.objects.create(
            email=user_data['email'],
            name=user_data['name'],
            role=user_data['role'],
            password=make_password(user_data['password']),
            is_active=True
        )
        users.append(user)
        print(f"Created user: {user.name} ({user.role})")

    # ===== ASSESSMENT DATA - FINANCIAL TRANSACTIONS =====
    # Comprehensive business finance data for demonstration

    transactions_data = [
        # ===== JOHN DOE (ADMIN) - Finance Manager Transactions =====
        # January 2024 Income
        {'user_email': 'john.doe@company.com', 'amount': 8500.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-01-01', 'notes': 'Monthly salary payment'},
        {'user_email': 'john.doe@company.com', 'amount': 2500.00, 'type': 'INCOME', 'category': 'Bonus', 'date': '2024-01-15', 'notes': 'Performance bonus'},
        {'user_email': 'john.doe@company.com', 'amount': 1200.00, 'type': 'INCOME', 'category': 'Consulting', 'date': '2024-01-20', 'notes': 'External consulting project'},

        # January 2024 Expenses
        {'user_email': 'john.doe@company.com', 'amount': 2800.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-01-01', 'notes': 'Office rent payment'},
        {'user_email': 'john.doe@company.com', 'amount': 450.00, 'type': 'EXPENSE', 'category': 'Utilities', 'date': '2024-01-05', 'notes': 'Electricity and internet'},
        {'user_email': 'john.doe@company.com', 'amount': 320.00, 'type': 'EXPENSE', 'category': 'Office Supplies', 'date': '2024-01-10', 'notes': 'Printer paper and stationery'},
        {'user_email': 'john.doe@company.com', 'amount': 680.00, 'type': 'EXPENSE', 'category': 'Travel', 'date': '2024-01-12', 'notes': 'Business trip to New York'},
        {'user_email': 'john.doe@company.com', 'amount': 150.00, 'type': 'EXPENSE', 'category': 'Software', 'date': '2024-01-18', 'notes': 'Accounting software subscription'},
        {'user_email': 'john.doe@company.com', 'amount': 220.00, 'type': 'EXPENSE', 'category': 'Marketing', 'date': '2024-01-25', 'notes': 'Digital marketing campaign'},

        # February 2024
        {'user_email': 'john.doe@company.com', 'amount': 8500.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-02-01', 'notes': 'Monthly salary payment'},
        {'user_email': 'john.doe@company.com', 'amount': 1800.00, 'type': 'INCOME', 'category': 'Consulting', 'date': '2024-02-10', 'notes': 'Client project completion'},
        {'user_email': 'john.doe@company.com', 'amount': 2800.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-02-01', 'notes': 'Office rent payment'},
        {'user_email': 'john.doe@company.com', 'amount': 520.00, 'type': 'EXPENSE', 'category': 'Utilities', 'date': '2024-02-05', 'notes': 'Monthly utilities'},
        {'user_email': 'john.doe@company.com', 'amount': 890.00, 'type': 'EXPENSE', 'category': 'Travel', 'date': '2024-02-14', 'notes': 'Conference attendance'},
        {'user_email': 'john.doe@company.com', 'amount': 340.00, 'type': 'EXPENSE', 'category': 'Office Supplies', 'date': '2024-02-20', 'notes': 'Office equipment'},

        # ===== SARAH SMITH (ANALYST) - Financial Analyst Transactions =====
        {'user_email': 'sarah.smith@company.com', 'amount': 6500.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-01-01', 'notes': 'Monthly salary'},
        {'user_email': 'sarah.smith@company.com', 'amount': 800.00, 'type': 'INCOME', 'category': 'Overtime', 'date': '2024-01-31', 'notes': 'End of month overtime'},
        {'user_email': 'sarah.smith@company.com', 'amount': 1800.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-01-01', 'notes': 'Apartment rent'},
        {'user_email': 'sarah.smith@company.com', 'amount': 120.00, 'type': 'EXPENSE', 'category': 'Utilities', 'date': '2024-01-05', 'notes': 'Electricity bill'},
        {'user_email': 'sarah.smith@company.com', 'amount': 85.00, 'type': 'EXPENSE', 'category': 'Transportation', 'date': '2024-01-10', 'notes': 'Monthly transit pass'},
        {'user_email': 'sarah.smith@company.com', 'amount': 250.00, 'type': 'EXPENSE', 'category': 'Professional Development', 'date': '2024-01-15', 'notes': 'Online course certification'},
        {'user_email': 'sarah.smith@company.com', 'amount': 6500.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-02-01', 'notes': 'Monthly salary'},
        {'user_email': 'sarah.smith@company.com', 'amount': 1800.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-02-01', 'notes': 'Apartment rent'},

        # ===== MIKE JOHNSON (ANALYST) - Department Head Transactions =====
        {'user_email': 'mike.johnson@company.com', 'amount': 7200.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-01-01', 'notes': 'Department head salary'},
        {'user_email': 'mike.johnson@company.com', 'amount': 1500.00, 'type': 'INCOME', 'category': 'Bonus', 'date': '2024-01-20', 'notes': 'Department performance bonus'},
        {'user_email': 'mike.johnson@company.com', 'amount': 2200.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-01-01', 'notes': 'House rent'},
        {'user_email': 'mike.johnson@company.com', 'amount': 180.00, 'type': 'EXPENSE', 'category': 'Utilities', 'date': '2024-01-05', 'notes': 'Home utilities'},
        {'user_email': 'mike.johnson@company.com', 'amount': 450.00, 'type': 'EXPENSE', 'category': 'Insurance', 'date': '2024-01-10', 'notes': 'Health insurance premium'},
        {'user_email': 'mike.johnson@company.com', 'amount': 320.00, 'type': 'EXPENSE', 'category': 'Transportation', 'date': '2024-01-15', 'notes': 'Car maintenance'},
        {'user_email': 'mike.johnson@company.com', 'amount': 7200.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-02-01', 'notes': 'Department head salary'},
        {'user_email': 'mike.johnson@company.com', 'amount': 2200.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-02-01', 'notes': 'House rent'},

        # ===== EMILY BROWN (VIEWER) - Team Lead Transactions =====
        {'user_email': 'emily.brown@company.com', 'amount': 5800.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-01-01', 'notes': 'Team lead salary'},
        {'user_email': 'emily.brown@company.com', 'amount': 1600.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-01-01', 'notes': 'Apartment rent'},
        {'user_email': 'emily.brown@company.com', 'amount': 95.00, 'type': 'EXPENSE', 'category': 'Utilities', 'date': '2024-01-05', 'notes': 'Electricity bill'},
        {'user_email': 'emily.brown@company.com', 'amount': 75.00, 'type': 'EXPENSE', 'category': 'Transportation', 'date': '2024-01-10', 'notes': 'Monthly transit pass'},
        {'user_email': 'emily.brown@company.com', 'amount': 5800.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-02-01', 'notes': 'Team lead salary'},
        {'user_email': 'emily.brown@company.com', 'amount': 1600.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-02-01', 'notes': 'Apartment rent'},

        # ===== DAVID WILSON (VIEWER) - Junior Analyst Transactions =====
        {'user_email': 'david.wilson@company.com', 'amount': 4800.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-01-01', 'notes': 'Junior analyst salary'},
        {'user_email': 'david.wilson@company.com', 'amount': 1300.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-01-01', 'notes': 'Shared apartment rent'},
        {'user_email': 'david.wilson@company.com', 'amount': 65.00, 'type': 'EXPENSE', 'category': 'Utilities', 'date': '2024-01-05', 'notes': 'Shared utilities'},
        {'user_email': 'david.wilson@company.com', 'amount': 60.00, 'type': 'EXPENSE', 'category': 'Transportation', 'date': '2024-01-10', 'notes': 'Monthly transit pass'},
        {'user_email': 'david.wilson@company.com', 'amount': 120.00, 'type': 'EXPENSE', 'category': 'Food', 'date': '2024-01-15', 'notes': 'Weekly groceries'},
        {'user_email': 'david.wilson@company.com', 'amount': 4800.00, 'type': 'INCOME', 'category': 'Salary', 'date': '2024-02-01', 'notes': 'Junior analyst salary'},
        {'user_email': 'david.wilson@company.com', 'amount': 1300.00, 'type': 'EXPENSE', 'category': 'Rent', 'date': '2024-02-01', 'notes': 'Shared apartment rent'},
    ]

    # Create transactions
    for tx_data in transactions_data:
        try:
            user = User.objects.get(email=tx_data['user_email'])
            Transaction.objects.create(
                user=user,
                amount=tx_data['amount'],
                type=tx_data['type'],
                category=tx_data['category'],
                date=tx_data['date'],
                notes=tx_data['notes']
            )
            print(f"Created transaction: {tx_data['type']} - {tx_data['category']} - ${tx_data['amount']} for {user.name}")
        except User.DoesNotExist:
            print(f"User {tx_data['user_email']} not found, skipping transaction")

    print("\n" + "="*70)
    print("ASSESSMENT DATA CREATED SUCCESSFULLY!")
    print("="*70)
    print("Login Credentials for Testing Role-Based Access:")
    print("="*70)
    for user_data in users_data:
        role_desc = {
            'ADMIN': 'Full Access (Users + Transactions + Dashboard)',
            'ANALYST': 'Transactions + Dashboard Analytics',
            'VIEWER': 'Read-Only Dashboard & Transactions'
        }
        print(f"📧 {user_data['email']}")
        print(f"   🔑 Password: {user_data['password']}")
        print(f"   👤 Role: {user_data['role']} - {role_desc[user_data['role']]}")
        print()

    print("📊 Sample Data Includes:")
    print("   • 5 Users with different roles")
    print("   • 40+ Financial transactions")
    print("   • Multiple categories (Salary, Rent, Travel, etc.)")
    print("   • 2 months of data for trend analysis")
    print("   • Realistic business expenses and income")
    print()
    print("🌐 Access Dashboard: http://127.0.0.1:8000/")
    print("="*70)

if __name__ == '__main__':
    clear_existing_data()
    create_your_custom_data()