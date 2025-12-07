from app import engine, Base
from sqlalchemy.orm import Session
from app import User, Exercise, Workout, WorkoutExercise
from datetime import date

# -------------------------
# Create tables if not exist
# -------------------------
Base.metadata.create_all(bind=engine)

# -------------------------
# Seed data
# -------------------------
with Session(engine) as db:
    # --- Users ---
    if not db.query(User).first():
        user1 = User(username="Alice")
        user2 = User(username="Bob")
        db.add_all([user1, user2])
        db.commit()
    else:
        user1 = db.query(User).filter_by(username="Alice").first()
        user2 = db.query(User).filter_by(username="Bob").first()

    # --- Exercises ---
    if not db.query(Exercise).first():
        exercises = [
            Exercise(name="Leg Press", muscle_group="Legs"),
            Exercise(name="Squat", muscle_group="Legs"),
            Exercise(name="Bench Press", muscle_group="Chest"),
            Exercise(name="Russian Twist", muscle_group="Core"),
            Exercise(name="Deadlift", muscle_group="Back"),
            Exercise(name="Bicep Curl", muscle_group="Arms"),
        ]
        db.add_all(exercises)
        db.commit()
    else:
        exercises = db.query(Exercise).all()

    # --- Workouts ---
    if not db.query(Workout).first():
        workout1 = Workout(user_id=user1.id, date=str(date.today()))
        workout2 = Workout(user_id=user2.id, date=str(date.today()))
        db.add_all([workout1, workout2])
        db.commit()
    else:
        workout1 = db.query(Workout).filter_by(user_id=user1.id).first()
        workout2 = db.query(Workout).filter_by(user_id=user2.id).first()

    # --- Workout Exercises ---
    if not db.query(WorkoutExercise).first():
        # Example for Alice's workout
        we1 = WorkoutExercise(
            workout_id=workout1.id,
            exercise_id=db.query(Exercise).filter_by(name="Squat").first().id,
            weight=30,
            sets=4,
            reps=8
        )
        we2 = WorkoutExercise(
            workout_id=workout1.id,
            exercise_id=db.query(Exercise).filter_by(name="Leg Press").first().id,
            weight=50,
            sets=3,
            reps=12
        )
        # Example for Bob's workout
        we3 = WorkoutExercise(
            workout_id=workout2.id,
            exercise_id=db.query(Exercise).filter_by(name="Bench Press").first().id,
            weight=40,
            sets=3,
            reps=10
        )
        db.add_all([we1, we2, we3])
        db.commit()

print("Database seeded ✅")
