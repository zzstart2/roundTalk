from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer
from app.schemas.auth import Token, LoginRequest
import jwt
from datetime import datetime, timedelta

router = APIRouter()
security = HTTPBearer()


@router.post("/login", response_model=Token)
async def login(login_data: LoginRequest):
    """Login endpoint"""
    # Mock authentication - replace with real logic
    if login_data.username == "admin" and login_data.password == "password":
        # Create JWT token
        payload = {
            "sub": login_data.username,
            "exp": datetime.utcnow() + timedelta(minutes=30)
        }
        token = jwt.encode(payload, "secret-key", algorithm="HS256")
        return Token(access_token=token, token_type="bearer")
    
    raise HTTPException(status_code=401, detail="Invalid credentials")


@router.post("/refresh")
async def refresh_token():
    """Refresh JWT token"""
    return {"message": "Token refresh not implemented yet"}