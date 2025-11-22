from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any

# User Schemas
class UserCreate(BaseModel):
    username: str
    password: str
    email: str
    full_name: str
    phone: str | None = None
    role: str = "patient"  # default role is patient


class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    full_name: str
    phone: Optional[str]
    role: str
    
    class Config:
        from_attributes = True   # instead of orm_mode

# Auth
class Token(BaseModel):
    access_token: str
    token_type: str

# Patient Schemas
class PatientBase(BaseModel):
    name: str
    age: int
    condition: Optional[str] = None

class PatientCreate(PatientBase):
    pass


class PatientOut(PatientBase):
    id: int
    owner_id: int
    class Config:
        orm_mode = True

# ---------- Response wrappers ----------
class RegisterResponse(BaseModel):
    status: bool
    msg: str
    data: UserOut

class LoginResponse(BaseModel):
    status: bool
    msg: str
    data: Dict[str, Any]  # will contain token + user