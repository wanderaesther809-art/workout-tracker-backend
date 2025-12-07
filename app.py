from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String

# -------------------------
# Database setup
# -------------------------
SQLALCHEMY_DATABASE_URL = "sqlite:///./workout.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
Base = declarative_base()

# -------------------------
# Models
# -------------------------
class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)

class Exercise(Base):
    __tablename__ = "exercise"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    muscle_group = Column(String, index=True)

class Workout(Base):
    __tablename__ = "workout"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    date = Column(String)

class WorkoutExercise(Base):
    __tablename__ = "workout_exercise"
    id = Column(Integer, primary_key=True, index=True)
    workout_id = Column(Integer)
    exercise_id = Column(Integer)
    weight = Column(Integer)
    sets = Column(Integer)
    reps = Column(Integer)

Base.metadata.create_all(bind=engine)

# -------------------------
# App setup
# -------------------------
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Routes
# -------------------------
@app.get("/")
def home():
    return {"message": "Backend is running 🚀"}

@app.get("/users")
def get_users():
    with Session(engine) as db:
        return db.query(User).all()

@app.get("/exercises")
def get_exercises():
    with Session(engine) as db:
        return db.query(Exercise).all()

@app.get("/workouts")
def get_workouts():
    with Session(engine) as db:
        return db.query(Workout).all()

@app.get("/workout_exercises")
def get_workout_exercises():
    with Session(engine) as db:
        return db.query(WorkoutExercise).all()

@app.post("/workouts")
def create_workout(workout: dict):
    with Session(engine) as db:
        existing = db.query(Workout).filter(
            Workout.user_id == workout["user_id"],
            Workout.date == workout["date"]
        ).first()
        if existing:
            raise HTTPException(
                status_code=400,
                detail="Workout for this user and date already exists."
            )
        new = Workout(**workout)
        db.add(new)
        db.commit()
        db.refresh(new)
        return new

@app.post("/workout_exercises")
def create_workout_exercise(exercise: dict):
    with Session(engine) as db:
        new = WorkoutExercise(**exercise)
        db.add(new)
        db.commit()
        db.refresh(new)
        return new

@app.delete("/workouts/{workout_id}")
def delete_workout(workout_id: int):
    with Session(engine) as db:
        workout = db.query(Workout).filter(Workout.id == workout_id).first()
        if not workout:
            raise HTTPException(status_code=404, detail="Workout not found")
        db.query(WorkoutExercise).filter(
            WorkoutExercise.workout_id == workout_id
        ).delete()
        db.delete(workout)
        db.commit()
        return {"message": "Workout deleted"}

@app.get("/personal_best")
def get_personal_best(user_id: int, exercise_id: int):
    with Session(engine) as db:
        result = (
            db.query(WorkoutExercise)
            .join(Workout, Workout.id == WorkoutExercise.workout_id)
            .filter(
                Workout.user_id == user_id,
                WorkoutExercise.exercise_id == exercise_id
            )
            .order_by(WorkoutExercise.weight.desc())
            .first()
        )
        if not result:
            return {"weight": None, "sets": None, "reps": None, "workout_id": None}

        return {
            "weight": result.weight,
            "sets": result.sets,
            "reps": result.reps,
            "workout_id": result.workout_id
        }
