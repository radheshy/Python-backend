from fastapi import APIRouter, HTTPException
from app.schemas import UserCreate, UserLogin, UserResponse

router = APIRouter()

# In-memory DB simulation
fake_users = {}

@router.post("/signup", response_model=UserResponse)
def signup(user: UserCreate):
    if user.email in fake_users:
        raise HTTPException(status_code=400, detail="User already exists")
    fake_users[user.email] = user.dict()
    return user

@router.post("/login")
def login(user: UserLogin):
    if user.email not in fake_users or fake_users[user.email]["password"] != user.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"token": f"fake-jwt-token-for-{user.email}"}
