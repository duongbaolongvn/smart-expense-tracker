"""Simple script to create a demo user."""
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db import models

def main():
    db: Session = SessionLocal()
    try:
        if not db.query(models.User).count():
            db.add(models.User(email="demo@example.com"))
            db.commit()
            print("Created demo user with id=1")
    finally:
        db.close()

if __name__ == "__main__":
    main()