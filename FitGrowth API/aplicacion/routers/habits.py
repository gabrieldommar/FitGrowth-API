from pydantic import BaseModel, Field
from fastapi import APIRouter

router = APIRouter(prefix="/habits", tags=["habits"])

class WeeklyHabits(BaseModel):
    training_days: int = Field(..., ge=1, le=7)
    weekly_sets: int = Field(..., ge=5, le=40)
    avg_intensity: float = Field(..., ge=5.0, le=10.0)
    sleep_hours: float = Field(..., ge=4.0, le=10.0)
    protein: float = Field(..., ge=0.8, le=3.0)
    caloric_surplus: int = Field(..., ge=-500, le=800)
    consistency_weeks: int = Field(..., ge=1, le=52)

habits_list = [{"training_days": 4, "weekly_sets": 20, "avg_intensity": 7.5, "sleep_hours": 7.0, "protein": 1.6, "caloric_surplus": 200, "consistency_weeks": 12}]

@router.post("/")
async def create_habit(habit: WeeklyHabits):
    habits_list.append(habit)
    return habit