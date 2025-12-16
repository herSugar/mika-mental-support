from fastapi import APIRouter, HTTPException, status, Depends
from app.models.user import UserCreate, UserLogin, Token, User, UserInDB
from app.utils.auth_utils import (
    get_password_hash,
    verify_password,
    create_access_token,
    get_current_user
)
from app.database.mongodb import get_database
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=Token)
async def register(user_data: UserCreate):
    """Register a new user"""
    db = get_database()
    
    # Check if user already exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Hash password
    hashed_password = get_password_hash(user_data.password)
    
    # Create user document
    user_doc = {
        "email": user_data.email,
        "name": user_data.name,
        "hashed_password": hashed_password,
        "auth_provider": user_data.auth_provider,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    # Insert user
    result = await db.users.insert_one(user_doc)
    
    # Create access token
    access_token = create_access_token(data={"sub": user_data.email})
    
    # Get created user
    created_user = await db.users.find_one({"_id": result.inserted_id})
    user_obj = User(
        id=str(created_user["_id"]),
        email=created_user["email"],
        name=created_user["name"],
        auth_provider=created_user["auth_provider"],
        created_at=created_user["created_at"]
    )
    
    logger.info(f"User registered: {user_data.email}")
    
    return Token(access_token=access_token, user=user_obj)

@router.post("/login", response_model=Token)
async def login(credentials: UserLogin):
    """Login user"""
    db = get_database()
    
    # Find user
    user = await db.users.find_one({"email": credentials.email})
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Verify password
    if not verify_password(credentials.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": credentials.email})
    
    user_obj = User(
        id=str(user["_id"]),
        email=user["email"],
        name=user["name"],
        auth_provider=user["auth_provider"],
        created_at=user["created_at"]
    )
    
    logger.info(f"User logged in: {credentials.email}")
    
    return Token(access_token=access_token, user=user_obj)

@router.get("/me", response_model=User)
async def get_current_user_info(current_user: UserInDB = Depends(get_current_user)):
    """Get current user information"""
    return User(
        id=str(current_user.id),
        email=current_user.email,
        name=current_user.name,
        auth_provider=current_user.auth_provider,
        created_at=current_user.created_at
    )

@router.post("/logout")
async def logout(current_user: UserInDB = Depends(get_current_user)):
    """Logout user (client-side token removal)"""
    logger.info(f"User logged out: {current_user.email}")
    return {"message": "Successfully logged out"}