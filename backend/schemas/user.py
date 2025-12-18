from pydantic import BaseModel, EmailStr
from enum import Enum

class Roles(str, Enum):
    admin = "admin"
    user = "user"

# --------------------------
# Schema for creating a user
# --------------------------
class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str

# --------------------------
# Schema for reading a user
# --------------------------
class UserRead(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: Roles

    model_config = {
        "from_attributes": True  # Pydantic v2 replacement for orm_mode
    }

# --------------------------
# Schema for login
# --------------------------
class UserLogin(BaseModel):
    email: EmailStr
    password: str
