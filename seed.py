from faker import Faker

from backend.app.db import SessionLocal
from backend.app.users.model import User
from backend.app.todos.model import Todo
from backend.app.core.security import hash_password

fake = Faker()

db = SessionLocal()

# Create users
for _ in range(5):

    user = User(
        username=fake.user_name(),
        email=fake.email(),
        hashed_password=hash_password("password123")
    )

    db.add(user)

db.commit()

users = db.query(User).all()

# Create todos
for user in users:

    for _ in range(100):

        todo = Todo(
            title=fake.sentence(),
            completed=False,
            user_id=user.id
        )

        db.add(todo)

db.commit()

print("Database seeded successfully")