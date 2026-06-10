from fastapi import HTTPException

from backend.app.todos import repository as todo_repository

def create_todo(db, todo_data, user_id): 
    return todo_repository.create(db, todo_data, user_id)

def get_todo_by_id(db, todo_id, user_id):
    todo = todo_repository.get_todo_by_id(db, todo_id, user_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

def get_all_todos(db, search=None):
    return todo_repository.get_all_todos(db, search)

def update_todo(db, todo_id, todo_data, user_id):
    if not todo_repository.get_todo_by_id(db, todo_id, user_id):
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo_repository.update_todo(db, todo_id, todo_data, user_id)

def delete_todo(db, todo_id, user_id):
    if not todo_repository.get_todo_by_id(db, todo_id, user_id):
        raise HTTPException(status_code=404, detail="Todo not found")
    todo_repository.delete_todo(db, todo_id, user_id)

    return {"detail": "Todo deleted successfully"}