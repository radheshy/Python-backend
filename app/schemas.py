from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str
    name: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    email: str
    name: str

class TaskCreate(BaseModel):
    title: str
    description: str
    assigned_to: str | None = None
    status: str = "Pending"

class TaskResponse(TaskCreate):
    id: int
