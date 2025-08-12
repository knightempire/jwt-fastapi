
from sqlalchemy.orm import Session
from schemas.models import User, RefreshToken
from utilites.security import get_password_hash, verify_password
from datetime import datetime

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def create_user(db: Session, username: str, password: str):
    hashed_password = get_password_hash(password)
    user = User(username=username, hashed_password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user

def save_refresh_token(db: Session, user_id: int, token: str):
    db.query(RefreshToken).filter(RefreshToken.user_id == user_id).delete()
    db.add(RefreshToken(user_id=user_id, token=token, created_at=str(datetime.utcnow())))
    db.commit()

def verify_and_rotate_refresh_token(db: Session, user_id: int, old_token: str, new_token: str):
    token_obj = db.query(RefreshToken).filter(RefreshToken.user_id == user_id, RefreshToken.token == old_token).first()
    if not token_obj:
        return False
    db.delete(token_obj)
    db.add(RefreshToken(user_id=user_id, token=new_token, created_at=str(datetime.utcnow())))
    db.commit()
    return True
