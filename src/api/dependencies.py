"""
API Dependencies
This module contains dependencies used across multiple API routes,
such as the database session provider.
"""
from src.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import Depends
from src.models.user import User
def get_db():
    """
    FastAPI dependency that provides a database session for a single request
    and ensures it's properly closed afterward.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
def get_current_user(db: Session = Depends(get_db)) -> User:
    """
    Placeholder dependency to simulate an authenticated user.
    In a real app, this would decode a JWT token to identify the user.
    For now, it just returns the first user found in the database.
    """
    user = db.query(User).first()
    if not user:
        # This will happen if the database is empty. Run seed_data.py.
        raise HTTPException(status_code=404, detail="No users found in database.")
    return user