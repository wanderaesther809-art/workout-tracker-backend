from sqlalchemy.orm import Session
from backend import models

def get_personal_best(db: Session, user_id: int, exercise_id: int):
    # Find the max weight for a specific user and exercise
    result = (
        db.query(models.WorkoutExercise)
        .join(models.Workout)
        .filter(models.Workout.user_id == user_id)
        .filter(models.WorkoutExercise.exercise_id == exercise_id)
        .order_by(models.WorkoutExercise.weight.desc())
        .first()
    )
    return result
