# ============================================================
# STUDENT MANAGEMENT SYSTEM - FastAPI + MySQL
#
# Install packages:
# pip install fastapi uvicorn sqlalchemy pymysql
#
# Before running this file:
# 1. Create the MySQL database using:
#       CREATE DATABASE student_db;
# 2. Replace YOUR_PASSWORD in DATABASE_URL with your MySQL
#    root password (URL-encode special characters if needed).
# 3. Run:
#       uvicorn sms_mysql:app --reload
# 4. Open:
#       http://127.0.0.1:8000/docs
# ============================================================

import os

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session


# ------------------------------------------------------------
# 1. FastAPI application
# ------------------------------------------------------------
app = FastAPI(title="Student Management System")


# ------------------------------------------------------------
# 2. MySQL database configuration
# ------------------------------------------------------------
# Option A: Replace YOUR_PASSWORD below with your MySQL password.
# Example: mysql+pymysql://root:MyPassword@localhost:3306/student_db
#
# If your password contains special characters such as @, encode
# them in the URL. For example, @ becomes %40.
#
# Option B: Set the DATABASE_URL environment variable instead.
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


# ------------------------------------------------------------
# 3. MySQL table model
# ------------------------------------------------------------
class StudentDB(Base):
    __tablename__ = "students"

    # MySQL automatically generates the next ID.
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String(255), nullable=False)
    marks = Column(Float, nullable=False)


# Create the students table if it does not already exist.
# The database student_db itself must be created in MySQL first.
Base.metadata.create_all(bind=engine)


# ------------------------------------------------------------
# 4. Pydantic request schema
# ------------------------------------------------------------
# ID is not included here because MySQL generates it automatically.
class Student(BaseModel):
    name: str
    age: int
    course: str
    marks: float


# ------------------------------------------------------------
# 5. Database session dependency
# ------------------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ------------------------------------------------------------
# Helper: convert a database student into a JSON-friendly dict
# ------------------------------------------------------------
def student_to_dict(student):
    return {
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }


# ------------------------------------------------------------
# 6. Home route
# ------------------------------------------------------------
@app.get("/")
def home():
    return {"message": "FastAPI + MySQL Student Management System"}


# ------------------------------------------------------------
# 7. CREATE - Add a new student
# ------------------------------------------------------------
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


# ------------------------------------------------------------
# 8. READ ALL - Get all students
# ------------------------------------------------------------
@app.get("/students")
def get_all_students(db: Session = Depends(get_db)):

    students = db.query(StudentDB).order_by(StudentDB.id).all()

    return {
        "count": len(students),
        "data": [student_to_dict(student) for student in students]
    }


# ------------------------------------------------------------
# 9. READ ONE - Get a student by ID
# ------------------------------------------------------------
@app.get("/students/{id}")
def get_student(id: int, db: Session = Depends(get_db)):

    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student_to_dict(student)


# ------------------------------------------------------------
# 10. UPDATE - Update student details
# ------------------------------------------------------------
@app.put("/students/{id}")
def update_student(
    id: int,
    updated_student: Student,
    db: Session = Depends(get_db)
):

    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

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


# ------------------------------------------------------------
# 11. DELETE - Delete a student by ID
# ------------------------------------------------------------
@app.delete("/students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):

    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}
