# 🚀 Zorvyn Backend

A **Django REST Framework** backend for managing **users, transactions, and analytics** with **role-based access control**.
Built for **fast, secure, and structured financial data management**.

---

## 🎯 Features

### 👤 User & Role Management

- Create, update, and manage users
- Roles:
  - `Viewer` – Read-only access
  - `Analyst` – Read transactions & analytics
  - `Admin` – Full control

- Activate/deactivate users

### 💰 Transaction Management

- Create, view, update, delete transactions
- Fields: `amount`, `type` (income/expense), `category`, `date`, `note`
- Filter by **date**, **category**, or **type**
- Soft delete supported

### 📊 Dashboard / Analytics

- **Total income**, **total expenses**, **net balance**
- **Monthly trends**
- **Recent transactions**

### 🔒 Authentication

- Token-based authentication
- Only authenticated users can access data

---

## ⚡ Quick Start

1. Clone the repo:

```bash
git clone <https://github.com/Aliyudntt/Zorvyn-Finance-Dashboard.git>
cd Zorvyn
```

2. Setup virtual environment & install dependencies:

```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # Mac/Linux
pip install -r requirements.txt
```

3. Apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

4. Create a superuser:

```bash
python manage.py createsuperuser
```

5. Start the server:

```bash
python manage.py runserver
```

---

## 🌐 API Endpoints

### 🔑 Authentication

**POST** `/api/auth/login/`
Request:

```json
{
  "username": "your_username",
  "password": "your_password"
}
```

Response:

```json
{
  "token": "your_auth_token"
}
```

### 👥 Users (Admin only)

- **GET** `/api/users/` – List users
- **POST** `/api/users/` – Create new user

### 💳 Transactions

- **GET** `/api/transactions/` – List transactions
- **POST** `/api/transactions/` – Create transaction
- **DELETE** `/api/transactions/{id}/` – Soft delete transaction
- Optional query params: `?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD`

### 📊 Analytics

- **GET** `/api/analytics/summary/` – Total income, expenses, net balance
- **GET** `/api/analytics/monthly/` – Monthly trends
- **GET** `/api/analytics/recent/` – Last 5 transactions

---

## 🛡 Authorization

Add the header for all protected endpoints:

```
Authorization: Token <your_token>
```

Role-based permissions:

| Role    | Access                               |
| ------- | ------------------------------------ |
| Viewer  | Read-only (transactions & analytics) |
| Analyst | Read transactions & analytics        |
| Admin   | Full CRUD (users & transactions)     |

---

## ⚡ Tips

- Soft deletes are implemented; deleted transactions won’t show in analytics.
- Ensure your user has the correct **role** for endpoints.
- Always include the **token** in your API requests.
