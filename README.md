# 🚀 FastAPI Todo Backend

A production-ready Todo Management REST API built with FastAPI, JWT Authentication, SQLAlchemy, and SQLite following a clean Repository-Service architecture.

---

## ✨ Features

- 🔐 JWT Authentication & Authorization
- 👤 User Registration & Login
- 📝 Create, Read, Update, Delete Todos
- 🔍 Search Todos by Title
- 📅 Created & Updated Timestamps
- 🗑️ Soft Delete Support
- 🏗️ Repository-Service Architecture
- 🛡️ Protected Routes with Bearer Token
- 📚 Automatic Swagger & ReDoc Documentation
- 🗄️ SQLite Database Integration
- 🌱 Database Seeding Support

---

## 🛠️ Tech Stack

### Backend

- FastAPI
- Python 3.11+
- SQLAlchemy ORM
- SQLite
- Pydantic

### Authentication

- JWT (JSON Web Tokens)
- Python-JOSE
- Passlib
- Bcrypt

### Development Tools

- Uvicorn
- VS Code
- Thunder Client / Postman
- Swagger UI

---

## 📂 Project Structure

```text
Todo/
│
├── app/
│   │
│   ├── core/
│   │   ├── auth.py
│   │   ├── config.py
│   │   └── security.py
│   │
│   ├── users/
│   │   ├── model.py
│   │   ├── schema.py
│   │   ├── repository.py
│   │   ├── service.py
│   │   └── router.py
│   │
│   ├── todos/
│   │   ├── model.py
│   │   ├── schema.py
│   │   ├── repository.py
│   │   ├── service.py
│   │   └── router.py
│   │
│   ├── db.py
│   │
│   └── seed.py
│
├── .env
├── .env.example
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Environment Variables

Create a `.env` file in the root directory.

```env
SECRET_KEY=your_super_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./todo.db
```

---

## 🚀 Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/your-username/fastapi-todo-backend.git
```

```bash
cd fastapi-todo-backend
```

---

### 2. Create Virtual Environment

#### Windows

```bash
python -m venv .venv
```

```bash
.venv\Scripts\activate
```

#### Linux / Mac

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create:

```bash
.env
```

Copy values from:

```bash
.env.example
```

---

### 5. Run Application

```bash
uvicorn main:app --reload
```

Server starts at:

```text
http://127.0.0.1:8000
```

---

## 🌱 Seed Database

To populate demo users and todos:

```bash
python -m app.seed
```

This will:

- Create sample users
- Create sample todos
- Generate test data automatically

---

## 🔑 Authentication Flow

### Register User

```http
POST /user/register
```

Request:

```json
{
  "username": "kishan",
  "email": "kishan@example.com",
  "password": "password123"
}
```

---

### Login User

```http
POST /user/login
```

Request:

```x-www-form-urlencoded
username=kishan@example.com
password=password123
```

Response:

```json
{
  "access_token": "jwt-token",
  "token_type": "bearer"
}
```

---

### Authorize

1. Copy access token.
2. Click **Authorize** in Swagger UI.
3. Paste:

```text
Bearer your_access_token
```

4. Click **Authorize**.

---

## 📚 API Documentation

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

Interactive API documentation with request testing support.

---

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

Clean API reference documentation.

---

## 📝 Main API Endpoints

### Authentication

| Method | Endpoint |
|----------|------------|
| POST | `/user/register` |
| POST | `/user/login` |

---

### Todos

| Method | Endpoint |
|----------|------------|
| POST | `/todos/` |
| GET | `/todos/` |
| GET | `/todos/{id}` |
| PUT | `/todos/{id}` |
| DELETE | `/todos/{id}` |

---

## 🔍 Search Todos

Example:

```http
GET /todos?search=shopping
```

Returns todos matching the search keyword.

---

## 🗑️ Soft Delete

Deleting a todo does not permanently remove it from the database.

```http
DELETE /todos/{id}
```

Instead:

```python
is_deleted = True
```

This preserves data integrity and enables future recovery.

---

## 🏗️ Architecture Overview

The project follows a layered architecture:

```text
Router
  ↓
Service
  ↓
Repository
  ↓
Database
```

### Router Layer

Handles:

- Request Validation
- Route Definitions
- Dependency Injection

### Service Layer

Handles:

- Business Logic
- Authentication Rules
- Data Validation

### Repository Layer

Handles:

- Database Operations
- Query Construction
- Persistence Logic

---

## 🔮 Future Improvements

- PostgreSQL Migration
- Alembic Database Migrations
- Docker Support
- Pagination
- Role-Based Access Control (RBAC)
- Refresh Tokens
- Rate Limiting
- Background Tasks
- Email Verification
- CI/CD Pipeline
- Unit & Integration Tests

---

## 📄 License

This project is licensed under the MIT License.

Feel free to use, modify, and distribute this project for personal or commercial purposes.

---

## 👨‍💻 Author

Built with FastAPI as a learning-to-production backend project demonstrating modern API development practices, authentication, database design, and clean architecture.
