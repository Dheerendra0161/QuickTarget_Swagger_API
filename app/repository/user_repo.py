from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.user import User


def get_user_by_username_or_email(db: Session, value: str):
    return db.query(User).filter(
        or_(User.username == value, User.email == value)
    ).first()