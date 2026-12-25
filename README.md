# StockFlow – Multi-Tenant Inventory Management System

## 1. Project Overview

StockFlow is a full-stack inventory management application designed to help multiple companies manage their products, warehouses, suppliers, and stock operations securely.

Each company has its own isolated data. Users can access the system according to their assigned roles.

## 2. Key Features

- Company registration and JWT authentication.
- Role-based access control (Admin, Manager, Staff).
- Multi-tenant data isolation.
- Product management with company-specific SKU validation.
- Warehouse management.
- Supplier management.
- Stock purchase and sales.
- Stock transfers between warehouses.
- Stock adjustments and returns.
- Stock ledger and stock-level tracking.
- Low-stock alerts.
- Weighted average cost calculation.
- API documentation using Swagger.
- Automated backend tests.

## 3. Technology Stack

**Backend**
- Python 3.12
- Django 5.2
- Django REST Framework
- PostgreSQL
- Simple JWT

**Frontend**
- React
- Vite
- JavaScript
- CSS

**Tools**
- Git
- VS Code
- Swagger / OpenAPI

## 4. Project Structure

```text
inventory-management/
│
├── backend/
│   ├── accounts/
│   ├── companies/
│   ├── products/
│   ├── warehouses/
│   ├── suppliers/
│   ├── inventory/
│   ├── config/
│   ├── manage.py
│   └── .env
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── README.md
│
└── README.md
```

## 5. Backend Setup

Open a terminal and navigate to the backend folder:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
pip install django djangorestframework psycopg[binary] django-filter djangorestframework-simplejwt django-cors-headers drf-spectacular python-dotenv
```

### Database Configuration

Create a PostgreSQL database named:

```text
inventory_db
```

Create a `.env` file inside the backend folder:

```env
DB_NAME=inventory_db
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
DB_HOST=localhost
DB_PORT=5432
```

Replace the password with your own local PostgreSQL password.

Apply migrations:

```bash
python manage.py migrate
```

Create an administrator:

```bash
python manage.py createsuperuser
```

Start the backend server:

```bash
python manage.py runserver
```

Backend URL:

http://127.0.0.1:8000/

## 6. Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm run dev
```

Frontend URL:

http://localhost:5173/

## 7. API Documentation

Swagger documentation:

http://127.0.0.1:8000/api/docs/

OpenAPI schema:

http://127.0.0.1:8000/api/schema/

## 8. Main API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/auth/signup/` | Company registration |
| POST | `/api/v1/auth/login/` | User login |
| POST | `/api/v1/auth/refresh/` | Refresh JWT |
| POST | `/api/v1/auth/invite/` | Invite users |
| GET/POST | `/api/v1/products/` | Product management |
| GET/POST | `/api/v1/warehouses/` | Warehouse management |
| GET/POST | `/api/v1/suppliers/` | Supplier management |
| GET | `/api/v1/stock-transactions/` | Stock transaction history |
| POST | `/api/v1/stock/purchase/` | Record stock purchase |
| POST | `/api/v1/stock/sale/` | Record stock sale |
| POST | `/api/v1/stock/transfer/` | Transfer stock |
| POST | `/api/v1/stock/adjustment/` | Adjust stock |
| POST | `/api/v1/stock/return/` | Record stock return |
| GET | `/api/v1/stock/levels/` | View stock levels |
| GET | `/api/v1/stock/low-stock/` | View low-stock alerts |

## 9. Running Automated Tests

From the backend directory:

```bash
python manage.py test
```

The project currently has 14 automated tests passing.

## 10. Security

- JWT-based authentication.
- Role-based permissions.
- Company-level data isolation.
- Environment variables for database credentials.
- Stock transaction history is maintained through an immutable ledger.
- Stock operations use database transactions.

## 11. Author

Developed as a Python Full Stack Developer Intern screening task.