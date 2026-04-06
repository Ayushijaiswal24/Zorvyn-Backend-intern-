
💰 Finance Dashboard Backend API

A production-ready backend system for managing financial data with Role-Based Access Control (RBAC), analytics endpoints, and a clean modular architecture.

This project demonstrates backend engineering best practices including API design, data modeling, validation, and access control enforcement.

📌 Table of Contents
Overview
Features
System Design
Tech Stack
Setup & Installation
API Documentation
Access Control
Data Modeling
Assumptions
Trade-offs
Future Improvements
📖 Overview

This backend powers a finance dashboard where users interact with financial records based on their roles.

The system supports:

Managing financial transactions
Role-based access restrictions
Aggregated analytics for dashboards
🚀 Features
1. User & Role Management
Custom user model
Role types:
Admin → Full control
Analyst → Read + analytics
Viewer → Dashboard-only access
User activation/deactivation
2. Financial Records
Full CRUD operations for transactions
Fields include:
Amount
Type (Income / Expense)
Category
Date
Notes
3. Dashboard APIs
Total income
Total expenses
Net balance
Category-wise aggregation
Recent transactions
Time-based trends
4. Filtering & Querying
Filter transactions by:
Date range
Category
Transaction type
5. Validation & Error Handling
Input validation (e.g., amount > 0)
Consistent API response structure
Proper HTTP status codes
🏗️ System Design

The project follows a modular architecture:

finance_backend/
│
├── users/        # User model & roles
├── finance/      # Transaction logic
├── dashboard/    # Aggregation APIs
├── core/         # Permissions & utilities
│
├── config/       # Project settings
└── manage.py
Design Principles
Separation of concerns
Scalable app structure
Clean API layer using Django REST Framework
Centralized permission handling
🛠️ Tech Stack
Layer	Technology
Backend	Django, DRF
Database	SQLite
Auth	JWT (optional)
Tools	VS Code, Git, GitHub
⚙️ Setup & Installation
1. Clone Repository
git clone https://github.com/Ayushijaiswal24/Zorvyn-Backend-intern-.git
cd Zorvyn-Backend-intern-
2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
3. Install Dependencies
pip install -r requirements.txt
4. Apply Migrations
python manage.py makemigrations
python manage.py migrate
5. Create Admin User
python manage.py createsuperuser
6. Run Server
python manage.py runserver
📡 API Documentation
🔐 Authentication
POST /api/auth/login/
👤 Users (Admin Only)
GET    /api/users/
POST   /api/users/
PATCH  /api/users/{id}/
DELETE /api/users/{id}/
💳 Transactions
GET    /api/transactions/
POST   /api/transactions/
PUT    /api/transactions/{id}/
DELETE /api/transactions/{id}/
Filters
/api/transactions/?type=income
/api/transactions/?category=food
/api/transactions/?start_date=2025-01-01&end_date=2025-02-01
📊 Dashboard
GET /api/dashboard/summary/
GET /api/dashboard/category/
GET /api/dashboard/trends/
✅ Sample Response
{
  "total_income": 75000,
  "total_expense": 30000,
  "net_balance": 45000
}
🔐 Access Control
Role	Permissions
Admin	Full access (CRUD + user management)
Analyst	Read transactions + analytics
Viewer	Dashboard-only access

Implemented using custom DRF permission classes.

🗃️ Data Modeling
User
email (unique)
name
role
is_active
Transaction
user (ForeignKey)
amount
type
category
date
notes
⚖️ Assumptions
Single currency system
Categories are stored as free-text
Each transaction belongs to one user
No multi-tenant architecture
🔄 Trade-offs
Decision	Trade-off
SQLite	Simplicity over scalability
No caching	Simpler logic, slower at scale
Basic RBAC	No fine-grained permissions
No async tasks	Simpler implementation
