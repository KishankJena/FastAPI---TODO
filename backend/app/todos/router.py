from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.core.auth import get_current_user
from backend.app.db import get_db
from backend.app.todos.model import Todo
from backend.app.todos.schema import TodoCreate, TodoResponse
from backend.app.todos import service as todos_service

router = APIRouter(prefix="/todos", tags=["todos"])


@router.post("/")
def create_todo(
    todo: TodoCreate,
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return todos_service.create_todo(db, todo, current_user.id)


@router.get("/")
def get_all_todos(
    # search:str = None,
    sort: str = "desc",
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return todos_service.get_all_todos(db)


@router.get("/{todo_id}")
def get_todo_by_id(
    todo_id: int,
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return todos_service.get_todo_by_id(db, todo_id, current_user.id)


@router.put("/{todo_id}")
def update_todo(
    todo_id: int,
    updated_todo: TodoCreate,
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return todos_service.update_todo(db, todo_id, updated_todo, current_user.id)


@router.delete("/{todo_id}")
def delete_todo(
    todo_id: int,
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return todos_service.delete_todo(db, todo_id, current_user.id)