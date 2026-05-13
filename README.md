# Expense Tracker API

A RESTful API built with FastAPI and PostgreSQL for tracking personal expenses. Features full CRUD operations, date filtering, category validation, and JWT authentication.

## Tech Stack

- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Authentication:** JWT (python-jose) + bcrypt (passlib)
- **Server:** Uvicorn

## Project Structure

```
expense-tracker-api/
├── app/
│   ├── __init__.py
│   ├── main.py        # FastAPI app and endpoints
│   ├── database.py    # DB connection and session
│   ├── models.py      # SQLAlchemy table definitions
│   ├── schemas.py     # Pydantic request/response models
│   └── auth.py        # JWT token and password hashing
├── .env
├── requirements.txt
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/expense-tracker-api.git
cd expense-tracker-api
```

### 2. Create and activate virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up PostgreSQL

```bash
psql postgres
CREATE DATABASE expense_tracker;
\q
```

### 5. Configure environment variables

Create a `.env` file in the root directory:

```
DATABASE_URL=postgresql://YOUR_MAC_USERNAME@localhost:5432/expense_tracker
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 6. Run the server

```bash
uvicorn app.main:app --reload
```

- API: http://localhost:8000
- Swagger docs: http://localhost:8000/docs

---

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/signup` | Create a new user account |
| POST | `/auth/login` | Login and receive JWT token |

#### Signup
```json
POST /auth/signup
{
  "name": "Mohammad",
  "email": "mohammad@example.com",
  "password": "securepassword"
}
```

#### Login
```json
POST /auth/login
{
  "email": "mohammad@example.com",
  "password": "securepassword"
}
```
Returns:
```json
{
  "access_token": "eyJ...",
  "token_type": "bearer"
}
```

---

### Expenses

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/expenses/` | Create a new expense |
| GET | `/expenses/` | Get all expenses (with optional filters) |
| GET | `/expenses/{id}` | Get a single expense by ID |
| PUT | `/expenses/{id}` | Update an expense |
| DELETE | `/expenses/{id}` | Delete an expense |

#### Create Expense
```json
POST /expenses/
{
  "amount": 25.50,
  "category": "Groceries",
  "description": "Weekly shopping",
  "date": "2026-04-18"
}
```

#### Valid Categories
`Groceries`, `Leisure`, `Electronics`, `Utilities`, `Clothing`, `Health`, `Others`

#### Filtering Expenses

```
GET /expenses/?filter=past_week
GET /expenses/?filter=past_month
GET /expenses/?filter=last_3_months
GET /expenses/?filter=custom&start_date=2026-01-01&end_date=2026-04-01
```

---

## Dependencies

```
fastapi
uvicorn
sqlalchemy
psycopg2-binary
pydantic
python-dotenv
python-jose[cryptography]
passlib[bcrypt]
```

Install all dependencies:
```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic python-dotenv "python-jose[cryptography]" "passlib[bcrypt]"
```