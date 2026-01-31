from pydantic import BaseModel, Field
from typing import Optional
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

class UserBase(BaseModel):
    age : int = Field(..., ge = 15, le = 80)
    sex : int = Field(..., ge = 0, le = 1)
    height_cm : float = Field(..., ge = 140, le = 210)
    weight_kg : float = Field(..., ge = 40, le = 200)
    body_fat_pct : Optional[float] = Field(None, ge = 5, le = 50)
    experience_level : int = Field(..., ge = 0, le = 2)

users_list = [{"age": 25, "sex": 0, "height_cm": 175, "weight_kg": 80.4, "body_fat_pct": None, "experience_level": 1}]

@router.post("/")
async def create_user(user: UserBase):
    users_list.append(user)
    return user

