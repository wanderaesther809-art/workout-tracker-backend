from pydantic import BaseModel

class PersonalBestOut(BaseModel):
    workout_id: int
    exercise_id: int
    sets: int
    reps: int
    weight: float

    class Config:
        from_attributes = True  # if using Pydantic v2
