from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from sqlalchemy import Column, Integer, String, Boolean, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ----------- Database Setup -----------
DATABASE_URL = "sqlite:///./todo.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    done = Column(Boolean, default=False)
    category = Column(String, default="生活")
    priority = Column(Integer, default=2)  # 1=高, 2=中, 3=低

Base.metadata.create_all(bind=engine)

# ----------- FastAPI App -----------
app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------- Schemas -----------
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    category: Optional[str] = "生活"
    priority: Optional[int] = 2

class TaskUpdate(BaseModel):
    done: bool

# ----------- API Endpoints -----------
@app.get("/tasks")
def get_tasks():
    db = SessionLocal()
    tasks = db.query(Task).order_by(Task.done, Task.priority).all()
    return tasks

@app.post("/tasks")
def add_task(task: TaskCreate):
    db = SessionLocal()
    new_task = Task(
        title=task.title,
        description=task.description,
        category=task.category,
        priority=task.priority
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@app.patch("/tasks/{task_id}")
def update_task(task_id: int, update: TaskUpdate):
    db = SessionLocal()
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        task.done = update.done
        db.commit()
        return task
    return {"error": "Task not found"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    db = SessionLocal()
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        db.delete(task)
        db.commit()
        return {"message": "Deleted"}
    return {"error": "Task not found"}
