from sqlmodel import Session, select
from models.user import User, UserCreate
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Optional
import uuid
import os

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT secret from environment
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET")
if not SECRET_KEY:
    raise ValueError("BETTER_AUTH_SECRET environment variable is not set")

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_user(db_session: Session, user: UserCreate) -> User:
    # Check if user already exists
    existing_user = db_session.exec(select(User).where(User.email == user.email)).first()
    if existing_user:
        raise ValueError("Email already registered")

    # Hash the password
    hashed_password = get_password_hash(user.password)

    # Create the user
    db_user = User(
        email=user.email,
        password_hash=hashed_password
    )
    db_session.add(db_user)
    db_session.commit()
    db_session.refresh(db_user)
    return db_user

def authenticate_user(db_session: Session, email: str, password: str) -> Optional[User]:
    user = db_session.exec(select(User).where(User.email == email)).first()
    if not user or not verify_password(password, user.password_hash):
        return None
    return user

def update_user_last_login(db_session: Session, user: User) -> User:
    user.updated_at = datetime.now()
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user