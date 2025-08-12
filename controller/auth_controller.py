from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from schemas.user import UserCreate, UserLogin, Token
from utilites.database import SessionLocal
from services.user_service import create_user, authenticate_user, save_refresh_token, get_user_by_username, verify_and_rotate_refresh_token
from utilites.jwt import create_access_token, create_refresh_token, decode_token

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def register(user: UserCreate, db: Session = Depends(get_db), response: Response = None):
    db_user = create_user(db, user.username, user.password)
    access_token = create_access_token({"sub": db_user.username})
    refresh_token = create_refresh_token({"sub": db_user.username})
    save_refresh_token(db, db_user.id, refresh_token)
    if response:
        response.set_cookie(key="refresh_token", value=refresh_token, httponly=True, samesite="strict")
    return Token(access_token=access_token, refresh_token=refresh_token)

def login(user: UserLogin, db: Session = Depends(get_db), response: Response = None):
    db_user = authenticate_user(db, user.username, user.password)
    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    access_token = create_access_token({"sub": db_user.username})
    refresh_token = create_refresh_token({"sub": db_user.username})
    save_refresh_token(db, db_user.id, refresh_token)
    if response:
        response.set_cookie(key="refresh_token", value=refresh_token, httponly=True, samesite="strict")
    return Token(access_token=access_token, refresh_token=refresh_token)

def refresh_token_endpoint(response: Response, db: Session = Depends(get_db), refresh_token: str = None):
    if refresh_token is None:
        # Try to get from cookie
        from fastapi import Request
        import inspect
        frame = inspect.currentframe().f_back
        request = frame.f_locals.get('request', None)
        if request:
            refresh_token = request.cookies.get("refresh_token")
    payload = decode_token(refresh_token)
    if not payload or "sub" not in payload:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    username = payload["sub"]
    user = get_user_by_username(db, username)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    new_access_token = create_access_token({"sub": username})
    new_refresh_token = create_refresh_token({"sub": username})
    rotated = verify_and_rotate_refresh_token(db, user.id, refresh_token, new_refresh_token)
    if not rotated:
        raise HTTPException(status_code=401, detail="Refresh token expired or already used")
    response.set_cookie(key="refresh_token", value=new_refresh_token, httponly=True, samesite="strict")
    return Token(access_token=new_access_token, refresh_token=new_refresh_token)
