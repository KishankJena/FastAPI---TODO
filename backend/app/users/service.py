from backend.app.core.security import hash_password, create_access_token, verify_password
from backend.app.users import repository as user_repository
from backend.app.users.model import User


def register_user(db, user_data):
    user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
    )
    return user_repository.create_user(db, user)


def login(db, credentials):
    user = user_repository.get_user_by_email(db, credentials.username)
    if not user:
        user = user_repository.get_user_by_username(db, credentials.username)

    if not user:
        return None

    if not verify_password(credentials.password, user.hashed_password):
        return None

    access_token = create_access_token(data={"sub": user.email})
    return access_token