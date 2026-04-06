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

def create_custom_users():
    """Create custom users interactively"""
    print("\n" + "="*50)
    print("CREATE YOUR OWN USERS")
    print("="*50)

    users = []

    while True:
        print("\nAdd a new user:")
        email = input("Email: ").strip()
        if not email:
            break

        name = input("Name: ").strip()
        role = input("Role (ADMIN/ANALYST/VIEWER): ").strip().upper()
        password = input("Password: ").strip()

        if role not in ['ADMIN', 'ANALYST', 'VIEWER']:
            print("Invalid role. Please choose ADMIN, ANALYST, or VIEWER.")
            continue

        user = User.objects.create(
            email=email,
            name=name,
            role=role,
            password=make_password(password),
            is_active=True
        )
        users.append(user)
        print(f"User {name} ({role}) created successfully!")

        more = input("Add another user? (y/n): ").strip().lower()
        if more != 'y':
            break

    return users

def create_custom_transactions(users):
    """Create custom transactions for users"""
    print("\n" + "="*50)
    print("CREATE YOUR OWN TRANSACTIONS")
    print("="*50)

    print("Available users:")
    for i, user in enumerate(users, 1):
        print(f"{i}. {user.name} ({user.email}) - {user.role}")

    while True:
        print("\nAdd a new transaction:")

        # Select user
        try:
            user_idx = int(input("Select user number: ")) - 1
            user = users[user_idx]
        except (ValueError, IndexError):
            print("Invalid user selection.")
            continue

        # Transaction details
        amount = float(input("Amount: "))
        tx_type = input("Type (INCOME/EXPENSE): ").strip().upper()
        category = input("Category (e.g., Salary, Rent, Food): ").strip()
        date = input("Date (YYYY-MM-DD): ").strip()
        notes = input("Notes (optional): ").strip()

        if tx_type not in ['INCOME', 'EXPENSE']:
            print("Invalid type. Please choose INCOME or EXPENSE.")
            continue

        Transaction.objects.create(
            user=user,
            amount=amount,
            type=tx_type,
            category=category,
            date=date,
            notes=notes
        )

        print(f"Transaction created for {user.name}: {tx_type} - {category} - ${amount}")

        more = input("Add another transaction? (y/n): ").strip().lower()
        if more != 'y':
            break

def show_summary(users):
    """Show summary of created data"""
    print("\n" + "="*60)
    print("YOUR CUSTOM DATA SUMMARY")
    print("="*60)

    for user in users:
        print(f"\n👤 {user.name} ({user.email}) - {user.role}")
        transactions = Transaction.objects.filter(user=user)
        if transactions:
            print("   📊 Transactions:")
            for tx in transactions:
                print(f"      {tx.date}: {tx.type} - {tx.category} - ${tx.amount}")
                if tx.notes:
                    print(f"         Notes: {tx.notes}")
        else:
            print("   📊 No transactions yet")

    print("\n" + "="*60)
    print("🎉 SETUP COMPLETE!")
    print("You can now login at: http://127.0.0.1:8000/")
    print("="*60)

if __name__ == '__main__':
    clear_existing_data()
    users = create_custom_users()
    if users:
        create_custom_transactions(users)
        show_summary(users)
    else:
        print("No users created. Please run the script again to add users and transactions.")