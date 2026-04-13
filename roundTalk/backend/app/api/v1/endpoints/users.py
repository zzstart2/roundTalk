from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.user import User, UserCreate
import uuid

router = APIRouter()

# Mock data for now
users_db = []


@router.post("/", response_model=User)
async def create_user(user: UserCreate):
    """Create a new user"""
    new_user = User(
        id=str(uuid.uuid4()),
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        is_active=True
    )
    users_db.append(new_user)
    return new_user


@router.get("/", response_model=List[User])
async def get_users():
    """Get all users"""
    return users_db


@router.get("/{user_id}", response_model=User)
async def get_user(user_id: str):
    """Get user by ID"""
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")