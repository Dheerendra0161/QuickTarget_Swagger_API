from passlib.context import CryptContext
from app.db.session import SessionLocal
from app.models.user import User

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def create_user(username, email, password):
    db = SessionLocal()

    hashed_password = pwd_context.hash(password)

    user = User(
        username=username,
        email=email,
        password_hash=hashed_password
    )

    db.add(user)
    db.commit()
    db.close()

    print(f"User {username} created")


print("SCRIPT STARTED")

if __name__ == "__main__":
    print("MAIN EXECUTING")
    create_user("dheerendra", "dheerendra@hes.com", "Dheer@123")
    create_user("vikas", "vikas@hes.com", "Vikas@123")