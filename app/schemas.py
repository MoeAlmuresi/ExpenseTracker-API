from pydantic import BaseModel
from typing import Optional
from datetime import date
from app.models import CategoryEnum

class ExpenseBase(BaseModel):
    amount : float
    category : CategoryEnum
    description : Optional[str] = None
    date : date


class ExpenseCreate(ExpenseBase):
    pass

class ExpenseResponse(ExpenseBase):
    id : int

    # tell Pydantic to read data from your SQLAlchemy model
    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True

class TokenResponse(BaseModel):
    access_token: str
    token_type: str