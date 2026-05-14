from fastapi import APIRouter, HTTPException, Depends, Form
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repository.user_repo import get_user_by_username_or_email
from app.core.security import verify_password, create_access_token

router = APIRouter(tags=["Auth"])


@router.post("/token")
def login(
    username: str = Form(
        ...,
        json_schema_extra={"example": ""}   # ✅ removes "string"
    ),
    password: str = Form(
        ...,
        json_schema_extra={"example": ""}   # ✅ removes "string"
    ),
    db: Session = Depends(get_db)
):
    user = get_user_by_username_or_email(db, username)

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    if not verify_password(password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid password")

    token = create_access_token({"sub": user.username})

    return {
        "access_token": token,
        "token_type": "bearer"
    }