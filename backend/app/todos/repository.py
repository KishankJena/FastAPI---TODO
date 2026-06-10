from sqlalchemy import asc, desc

from backend.app.todos.model import Todo


def create(db, todo_data, user_id):
    todo = Todo(
        title=todo_data.title,
        completed=todo_data.completed,
        user_id=user_id,
    )
    db.add(todo)
    db.commit()
    db.refresh(todo)

    return todo


def get_todo_by_id(db, todo_id, user_id=None):
    query = db.query(Todo).filter(Todo.id == todo_id,
                                  Todo.is_deleted == False)
    if user_id is not None:
        query = query.filter(Todo.user_id == user_id)
    return query.first()

# def get_all_todos(db, todo_id, search):
#     return (
#         db.query(Todo).filter(Todo.id == todo_id, Todo.is_deleted == False).first()
#     )
def get_all_todos(
    db,
    user_id=None,
    search=None,
    sort="desc"
):
    query = db.query(Todo).filter(
        Todo.is_deleted == False
    )

    if user_id is not None:
        query = query.filter(
            Todo.user_id == user_id
        )

    if search:
        query = query.filter(
            Todo.title.ilike(f"%{search}%")
        )

    if sort.lower() == "asc":
        query = query.order_by(
            asc(Todo.created_at)
        )
    else:
        query = query.order_by(
            desc(Todo.created_at)
        )

    return query.all()
def update_todo(db, todo_id, todo_data, user_id=None):
    query = db.query(Todo).filter(Todo.id == todo_id)
    if user_id is not None:
        query = query.filter(Todo.user_id == user_id)
    todo = query.first()
    if not todo:
        return None

    for key, value in todo_data.model_dump().items():
        setattr(todo, key, value)

    db.commit()
    db.refresh(todo)

    return todo

# def delete_todo(db, todo_id, user_id=None):
#     query = db.query(Todo).filter(Todo.id == todo_id)
#     if user_id is not None:
#         query = query.filter(Todo.user_id == user_id)
#     todo = query.first()
#     if not todo:
#         return None

#     db.delete(todo)
#     db.commit()

def delete_todo(db, todo_id):
    todo = db.query(Todo).filter(Todo.id == todo_id, Todo.is_deleted == False).first()
    if not todo:
        return None
    todo.is_deleted = True
    db.commit()

    return True