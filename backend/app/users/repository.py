from backend.app.users.model import User

def get_user_by_username(db, username: str):
    return db.query(User).filter(User.username == username).first()

def get_user_by_email(db, email: str):
    return db.query(User).filter(User.email == email).first()

    
def create_user(db, user: User):
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user