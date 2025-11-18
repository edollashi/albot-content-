"""
Authentication Routes
Login, Register, Current User
"""
from fastapi import APIRouter, HTTPException, Depends, Header
from typing import Optional
from models_auth import LoginRequest, RegisterRequest, TokenResponse, PasswordChangeRequest
from models_attendance_grades import User
from auth_utils import hash_password, verify_password, create_access_token, decode_access_token
from motor.motor_asyncio import AsyncIOMotorClient
import os

# Router
router = APIRouter(prefix="/api/auth", tags=["Authentication"])

# MongoDB connection
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
DB_NAME = os.environ.get("DB_NAME", "albot_edu")
db = client[DB_NAME]


async def get_current_user(authorization: Optional[str] = Header(None)) -> dict:
    """Get current user from JWT token"""
    if not authorization:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    # Extract token from "Bearer <token>"
    try:
        scheme, token = authorization.split()
        if scheme.lower() != "bearer":
            raise HTTPException(status_code=401, detail="Invalid authentication scheme")
    except ValueError:
        raise HTTPException(status_code=401, detail="Invalid authorization header")
    
    # Decode token
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid token payload")
    
    # Get user from database
    user = await db.users_clean.find_one({"id": user_id}, {"_id": 0})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user


@router.post("/login", response_model=TokenResponse)
async def login(login_data: LoginRequest):
    """Login endpoint"""
    # Find user by email
    user = await db.users_clean.find_one({"email": login_data.email}, {"_id": 0})
    
    if not user:
        raise HTTPException(status_code=401, detail="Email ose password gabim")
    
    # Verify password
    if not verify_password(login_data.password, user.get("password_hash", "")):
        raise HTTPException(status_code=401, detail="Email ose password gabim")
    
    # Create access token
    access_token = create_access_token(data={"sub": user["id"], "role": user["role"]})
    
    # Remove sensitive data
    user_data = {k: v for k, v in user.items() if k != "password_hash"}
    
    return TokenResponse(
        access_token=access_token,
        user=user_data
    )


@router.post("/register", response_model=TokenResponse)
async def register(register_data: RegisterRequest):
    """Register new user"""
    # Check if email already exists
    existing = await db.users_clean.find_one({"email": register_data.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email tashmë ekziston")
    
    # Create user
    user = User(
        first_name=register_data.first_name,
        last_name=register_data.last_name,
        email=register_data.email,
        role=register_data.role,
        password_hash=hash_password(register_data.password),
        class_id=register_data.class_id,
        grade=register_data.grade,
        children_ids=register_data.children_ids or []
    )
    
    user_dict = user.model_dump()
    await db.users_clean.insert_one(user_dict)
    
    # Create access token
    access_token = create_access_token(data={"sub": user.id, "role": user.role})
    
    # Remove sensitive data
    user_data = {k: v for k, v in user_dict.items() if k != "password_hash"}
    
    return TokenResponse(
        access_token=access_token,
        user=user_data
    )


@router.get("/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    """Get current user info"""
    # Remove sensitive data
    user_data = {k: v for k, v in current_user.items() if k != "password_hash"}
    return user_data


@router.post("/change-password")
async def change_password(
    password_data: PasswordChangeRequest,
    current_user: dict = Depends(get_current_user)
):
    """Change user password"""
    # Verify old password
    if not verify_password(password_data.old_password, current_user.get("password_hash", "")):
        raise HTTPException(status_code=400, detail="Password i vjetër gabim")
    
    # Hash new password
    new_hash = hash_password(password_data.new_password)
    
    # Update in database
    await db.users_clean.update_one(
        {"id": current_user["id"]},
        {"$set": {"password_hash": new_hash}}
    )
    
    return {"message": "Password u ndryshua me sukses"}


@router.post("/logout")
async def logout():
    """Logout endpoint (client-side token removal)"""
    return {"message": "Logged out successfully"}
