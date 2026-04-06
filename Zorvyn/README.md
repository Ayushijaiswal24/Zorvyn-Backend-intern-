# Finance Dashboard Backend

A Django + Django REST Framework backend for a finance dashboard system with role-based access control, financial records, and summary analytics.

## Features

- **User Management**: Custom user model with roles (`ADMIN`, `ANALYST`, `VIEWER`), user activation/deactivation
- **Authentication**: JWT authentication with SimpleJWT
- **Financial Records**: CRUD operations for transactions (income/expense) with filtering, search, pagination, and soft delete
- **Dashboard Summaries**: Aggregated data including total income/expense, net balance, category totals, recent activity, and monthly trends
- **Role-Based Access Control**:
  - `ADMIN`: Full access to users and transactions
  - `ANALYST`: Read access to transactions and summaries
  - `VIEWER`: Read-only access to summaries
- **Data Persistence**: SQLite database
- **API Documentation**: Swagger UI at `/swagger/`
- **Testing**: Unit tests included

## API Endpoints

### Authentication
- `POST /api/token/`: Obtain JWT token
- `POST /api/token/refresh/`: Refresh JWT token
- `POST /api/register/`: Register new user
- `GET /api/users/me/`: Get current user info

### Users (Admin only)
- `GET /api/users/`: List users
- `POST /api/users/{id}/enable/`: Activate user
- `POST /api/users/{id}/disable/`: Deactivate user

### Transactions
- `GET /api/transactions/`: List transactions (with filtering: `?type=INCOME&category=Salary&start_date=2023-01-01&end_date=2023-12-31&search=lunch`)
- `POST /api/transactions/`: Create transaction
- `GET /api/transactions/{id}/`: Get transaction
- `PUT /api/transactions/{id}/`: Update transaction
- `DELETE /api/transactions/{id}/`: Soft delete transaction

### Dashboard
- `GET /api/dashboard/summary/`: Get summary data

## Setup

1. Create a virtual environment and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Run migrations:

```powershell
python manage.py migrate
```

4. Create a superuser (optional but useful for admin testing):

```powershell
python manage.py createsuperuser
```

5. Start the development server:

```powershell
python manage.py runserver
```

## Testing

Run tests with:

```powershell
python manage.py test
```

## API Documentation

Access Swagger UI at `http://localhost:8000/swagger/` when the server is running.

## API Endpoints

- `POST /api/token/` - obtain access and refresh tokens
- `POST /api/token/refresh/` - refresh access token
- `GET /api/users/` - list users (admin only)
- `POST /api/users/` - create user (admin only)
- `GET /api/transactions/` - list transactions (admin/analyst)
- `POST /api/transactions/` - create transaction (admin only)
- `GET /api/dashboard/summary/` - dashboard analytics (all roles)

## Frontend Integration

A simple dashboard UI is available at the application root once the server is running.

- Visit `http://127.0.0.1:8000/`
- Login with a valid user email and password
- View summary analytics, category totals, monthly trends, and recent activity

The frontend is served from `frontend/templates/index.html` and consumes the backend API directly.

## Deployment with Docker

Build and run the application in a container:

```powershell
docker build -t finance-backend .
docker run -p 8000:8000 finance-backend
```

Or using docker-compose:

```powershell
docker-compose up --build
```

To run migrations inside the container:

```powershell
docker-compose run web python manage.py migrate
```

## Assumptions

- Authentication uses JWT tokens for API access.
- `VIEWER` role can only access dashboard analytics, not transaction or user management endpoints.
- Soft delete is not implemented; records are deleted permanently.
- SQLite is used for persistence for simplicity.
