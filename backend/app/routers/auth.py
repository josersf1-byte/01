from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.entities import User
from app.schemas.common import Token, UserLogin
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=Token)
def login(payload: UserLogin, db: Session = Depends(get_db)):
    token = AuthService(db).login(payload.email, payload.password)
    if not token:
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    return Token(access_token=token)


@router.get("/users")
def list_users(db: Session = Depends(get_db)):
    users = db.execute(select(User)).scalars().all()
    return [{"id": u.id, "name": u.name, "email": u.email, "role": u.role.value} for u in users]
