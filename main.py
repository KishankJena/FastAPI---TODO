from fastapi import FastAPI
from app.todos.router import router as todo_router
from app.users.router import router as user_router
from app.db import Base, engine
from app.todos.model import Todo
from app.users.model import User
from fastapi.middleware.cors import CORSMiddleware


Base.metadata.create_all(bind = engine)
app = FastAPI()
app.include_router(todo_router)
app.include_router(user_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
@app.get("/")
def read_root():
    return {"Message": "Laadle, Welcome to ur first Self-written FASTAPI code!!!"}