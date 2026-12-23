# ============================================================
# STUDENT MANAGEMENT SYSTEM - FastAPI + MySQL
# Backend API with CRUD operations
# ============================================================

import os

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# 1. FastAPI application
app = FastAPI(title="Student Management System")

# Allow the Flask page (port 5001) to call this API (port 8000).
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5001", "http://localhost:5001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. MySQL database configuration
# Replace YOUR_PASSWORD with your MySQL root password.
# If the password contains special URL characters (for example @),
# URL-encode those characters. Alternatively, set DATABASE_URL
# as an environment variable before starting the backend.
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:Sathvik%40123@localhost:3306/student_db"
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

# 3. MySQL table model
class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String(255), nullable=False)
    marks = Column(Float, nullable=False)

# Create the students table if it does not already exist.
# Create the student_db database itself in MySQL Workbench first.
Base.metadata.create_all(bind=engine)

# 4. Pydantic request schema
# MySQL generates the student ID automatically.
class Student(BaseModel):
    name: str
    age: int
    course: str
    marks: float

# 5. Database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Convert a database student into a JSON-friendly dictionary.
def student_to_dict(student):
    return {
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }

# 6. Home route
@app.get("/")
def home():
    return {"message": "FastAPI + MySQL Student Management System"}

# 7. CREATE - Add a new student
@app.post("/students", status_code=201)
def add_student(student: Student, db: Session = Depends(get_db)):
    new_student = StudentDB(
        name=student.name,
        age=student.age,
        course=student.course,
        marks=student.marks
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "Student added successfully",
        "data": student_to_dict(new_student)
    }

# 8. READ ALL - Get all students
@app.get("/students")
def get_all_students(db: Session = Depends(get_db)):
    students = db.query(StudentDB).order_by(StudentDB.id).all()

    return {
        "count": len(students),
        "data": [student_to_dict(student) for student in students]
    }

# 9. READ ONE - Get a student by ID
@app.get("/students/{id}")
def get_student(id: int, db: Session = Depends(get_db)):
    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student_to_dict(student)

# 10. UPDATE - Update student details
@app.put("/students/{id}")
def update_student(
    id: int,
    updated_student: Student,
    db: Session = Depends(get_db)
):
    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = updated_student.name
    student.age = updated_student.age
    student.course = updated_student.course
    student.marks = updated_student.marks

    db.commit()
    db.refresh(student)

    return {
        "message": "Student updated successfully",
        "data": student_to_dict(student)
    }

# 11. DELETE - Delete a student by ID
@app.delete("/students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}
