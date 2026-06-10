# FastAPI Todo App

A small full-stack Todo application with a FastAPI backend and a React/Vite frontend.

## What is in this repo?

```text
Todo/
├── backend/
│   └── app/
│       ├── core/
│       │   ├── auth.py
│       │   ├── config.py
│       │   └── security.py
│       ├── todos/
│       │   ├── model.py
│       │   ├── repository.py
│       │   ├── router.py
│       │   ├── schema.py
│       │   └── service.py
│       ├── users/
│       │   ├── model.py
│       │   ├── repository.py
│       │   ├── router.py
│       │   ├── schema.py
│       │   └── service.py
│       └── db.py
├── frontend/
│   ├── src/
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── main.py
├── seed.py
├── requirements.txt
├── todos.db
├── .env
└── README.md
```

## Features

- FastAPI REST API
- JWT-based authentication
- SQLite database
- Todo create / read / update / delete flows
- CORS enabled for frontend access
- React + Vite frontend in the `frontend/` folder

## Tech stack

- Backend: FastAPI, SQLAlchemy, Pydantic
- Auth: JWT, passlib / bcrypt helpers
- Database: SQLite
- Frontend: React, Vite, Axios

## Environment setup

Create a `.env` file in the project root using the values from `.env.example`:

```env
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./todos.db
```

## Run the backend

1. Create and activate a virtual environment
2. Install dependencies

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

3. Start the API

```bash
uvicorn main:app --reload
```

Default backend URL:

```text
http://127.0.0.1:8000
```

Swagger docs:

```text
http://127.0.0.1:8000/docs
```

## Run the frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend usually runs on:

```text
http://127.0.0.1:5173
```

## Seed sample data

```bash
python seed.py
```

This fills the SQLite database with demo users and todos.

## Main API endpoints

### Auth

- POST `/user/register`
- POST `/user/login`

### Todos

- POST `/todos/`
- GET `/todos/`
- GET `/todos/{todo_id}`
- PUT `/todos/{todo_id}`
- DELETE `/todos/{todo_id}`

## Notes

- The backend entry point is `main.py`.
- The database file used by the app is `todos.db`.
- The FastAPI app includes the todo and user routers from `backend/app/`.

