# # main.py

# from fastapi import FastAPI
# from models import Task
# from database import tasks

# app = FastAPI()

# # -------------------------
# # Root endpoint
# # -------------------------
# @app.get("/")
# def home():
#     return {"message": "Welcome to Task API!"}

# # -------------------------
# # Create Task
# # -------------------------
# @app.post("/tasks")
# def create_task(task: Task):
#     tasks.append(task)
#     return {"message": "Task added successfully", "task": task}

# # -------------------------
# # Get All Tasks
# # -------------------------
# @app.get("/tasks")
# def get_all_tasks():
#     return tasks

# # -------------------------
# # Get Task by ID
# # -------------------------
# @app.get("/tasks/{task_id}")
# def get_task(task_id: int):
#     for task in tasks:
#         if task.id == task_id:
#             return task
#     return {"error": "Task not found"}

# # -------------------------
# # Update Task by ID
# # -------------------------
# @app.put("/tasks/{task_id}")
# def update_task(task_id: int, updated_task: Task):
#     for index, task in enumerate(tasks):
#         if task.id == task_id:
#             tasks[index] = updated_task
#             return {"message": "Task updated successfully", "task": updated_task}
#     return {"error": "Task not found"}

# # -------------------------
# # Delete Task by ID
# # -------------------------
# @app.delete("/tasks/{task_id}")
# def delete_task(task_id: int):
#     for task in tasks:
#         if task.id == task_id:
#             tasks.remove(task)
#             return {"message": "Task deleted"}
#     return {"error": "Task not found"}


# main.py

# from fastapi import FastAPI, HTTPException
# from models import Task
# from database import tasks

# app = FastAPI()

# # -------------------------
# # Root endpoint
# # -------------------------
# @app.get("/")
# def home():
#     return {"message": "Welcome to Task API!"}

# # -------------------------
# # Create Task
# # -------------------------
# @app.post("/tasks")
# def create_task(task: Task):
#     # Validate ID
#     if task.id <= 0:
#         raise HTTPException(status_code=400, detail="Task id must be a positive integer")
    
#     # Validate title and description
#     if not task.title.strip() or not task.description.strip():
#         raise HTTPException(status_code=400, detail="Title and description cannot be empty")
    
#     # Check duplicate ID
#     for t in tasks:
#         if t.id == task.id:
#             raise HTTPException(status_code=400, detail=f"Task with id {task.id} already exists")
    
#     tasks.append(task)
#     return {"message": "Task added successfully", "task": task}

# # -------------------------
# # Get All Tasks
# # -------------------------
# @app.get("/tasks")
# def get_all_tasks():
#     return tasks

# # -------------------------
# # Get Task by ID
# # -------------------------
# @app.get("/tasks/{task_id}")
# def get_task(task_id: int):
#     for task in tasks:
#         if task.id == task_id:
#             return task
#     raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")

# # -------------------------
# # Update Task by ID
# # -------------------------
# @app.put("/tasks/{task_id}")
# def update_task(task_id: int, updated_task: Task):
#     # Validate ID
#     if updated_task.id <= 0:
#         raise HTTPException(status_code=400, detail="Task id must be a positive integer")
    
#     # Validate title and description
#     if not updated_task.title.strip() or not updated_task.description.strip():
#         raise HTTPException(status_code=400, detail="Title and description cannot be empty")
    
#     for index, task in enumerate(tasks):
#         if task.id == task_id:
#             tasks[index] = updated_task
#             return {"message": "Task updated successfully", "task": updated_task}
    
#     raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")

# # -------------------------
# # Delete Task by ID
# # -------------------------
# @app.delete("/tasks/{task_id}")
# def delete_task(task_id: int):
#     for task in tasks:
#         if task.id == task_id:
#             tasks.remove(task)
#             return {"message": "Task deleted"}
#     raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")

# main.py

# from fastapi import FastAPI, Depends, HTTPException
# from sqlalchemy.orm import Session
# from pydantic import BaseModel

# from database import SessionLocal, engine
# from models import Task, Base

# # Create tables
# Base.metadata.create_all(bind=engine)

# app = FastAPI()

# # -------------------------
# # Pydantic Schemas
# # -------------------------

# class TaskCreate(BaseModel):
#     title: str
#     description: str | None = None

# class TaskResponse(BaseModel):
#     id: int
#     title: str
#     description: str | None

#     class Config:
#         from_attributes = True   # IMPORTANT for SQLAlchemy


# # -------------------------
# # DB Dependency
# # -------------------------
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


# # -------------------------
# # Home
# # -------------------------
# @app.get("/")
# def home():
#     return {"message": "Welcome to Task API with PostgreSQL!"}


# # -------------------------
# # Create Task
# # -------------------------
# @app.post("/tasks", response_model=TaskResponse)
# def create_task(task: TaskCreate, db: Session = Depends(get_db)):

#     new_task = Task(
#         title=task.title,
#         description=task.description
#     )

#     db.add(new_task)
#     db.commit()
#     db.refresh(new_task)

#     return new_task


# # -------------------------
# # Get All Tasks
# # -------------------------
# @app.get("/tasks", response_model=list[TaskResponse])
# def get_all_tasks(db: Session = Depends(get_db)):
#     return db.query(Task).all()


# # -------------------------
# # Get Task by ID
# # -------------------------
# @app.get("/tasks/{task_id}", response_model=TaskResponse)
# def get_task(task_id: int, db: Session = Depends(get_db)):
#     task = db.query(Task).filter(Task.id == task_id).first()

#     if not task:
#         raise HTTPException(status_code=404, detail="Task not found")

#     return task


# # -------------------------
# # Update Task
# # -------------------------
# @app.put("/tasks/{task_id}", response_model=TaskResponse)
# def update_task(task_id: int, updated: TaskCreate, db: Session = Depends(get_db)):

#     task = db.query(Task).filter(Task.id == task_id).first()

#     if not task:
#         raise HTTPException(status_code=404, detail="Task not found")

#     task.title = updated.title
#     task.description = updated.description

#     db.commit()
#     db.refresh(task)

#     return task


# # -------------------------
# # Delete Task
# # -------------------------
# @app.delete("/tasks/{task_id}")
# def delete_task(task_id: int, db: Session = Depends(get_db)):
#     task = db.query(Task).filter(Task.id == task_id).first()

#     if not task:
#         raise HTTPException(status_code=404, detail="Task not found")

#     db.delete(task)
#     db.commit()

#     return {"message": "Task deleted successfully"}

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import SessionLocal, engine
from models import Task, Base

# -------------------------
# Create tables
# -------------------------
Base.metadata.create_all(bind=engine)

# -------------------------
# FastAPI app instance
# -------------------------
app = FastAPI()

# -------------------------
# Pydantic Schemas
# -------------------------
class TaskCreate(BaseModel):
    title: str
    description: str | None = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None

    class Config:
        from_attributes = True  # Important for SQLAlchemy models

# -------------------------
# DB Dependency
# -------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------------------------
# Home Route
# -------------------------
@app.get("/")
def home():
    return {"message": "Welcome to Task API with PostgreSQL!"}

# -------------------------
# Create Task
# -------------------------
@app.post("/tasks", response_model=TaskResponse)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    new_task = Task(title=task.title, description=task.description)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

# -------------------------
# Get All Tasks
# -------------------------
@app.get("/tasks", response_model=list[TaskResponse])
def get_all_tasks(db: Session = Depends(get_db)):
    return db.query(Task).all()

# -------------------------
# Get Task by ID
# -------------------------
@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# -------------------------
# Update Task
# -------------------------
@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, updated: TaskCreate, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.title = updated.title
    task.description = updated.description
    db.commit()
    db.refresh(task)
    return task

# -------------------------
# Delete Task
# -------------------------
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return {"message": "Task deleted successfully"}

