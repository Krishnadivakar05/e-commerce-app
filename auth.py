from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr
from passlib.context import CryptContext
from database import db
import jwt

router = APIRouter(prefix="/api", tags=["Auth"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET_KEY = "your_secret_key_here"
ALGORITHM = "HS256"

class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str = "customer" # Default role is customer

class UserLogin(BaseModel):
    email: str
    password: str

@router.post("/register")
async def register(user: UserRegister):
    existing = await db.users.find_one({"email": user.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = pwd_context.hash(user.password[:72])
    user_dict = {
        "username": user.username,
        "email": user.email,
        "password": hashed_password,
        "role": user.role
    }
    await db.users.insert_one(user_dict)
    return {"message": "User registered successfully"}

@router.post("/login")
async def login(user: UserLogin):
    db_user = await db.users.find_one({"email": user.email})
    if not db_user or not pwd_context.verify(user.password[:72], db_user["password"]):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    # Safe check: Oru vela old user-ku role illana default-ah "customer" nu eduthukum
    user_role = db_user.get("role", "customer")
    
    token_data = {"sub": db_user["email"], "role": user_role}
    token = jwt.encode(token_data, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token, "token_type": "bearer", "role": user_role}