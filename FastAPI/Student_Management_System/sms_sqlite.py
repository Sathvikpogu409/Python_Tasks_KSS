# ============================================================
# FastAPI Student Management System (CRUD) - SQLite Database
# Based on the structure of the TODO SQLite reference file
# ============================================================

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, ConfigDict
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# ------------------------------------------------------------
# Create FastAPI App
# ------------------------------------------------------------
app = FastAPI()

# ------------------------------------------------------------
# Database Configuration
# ------------------------------------------------------------
DATABASE_URL = "sqlite:///./students.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# ------------------------------------------------------------
# Database Model (Table)
# ------------------------------------------------------------
class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String, nullable=False)
    marks = Column(Float, nullable=False)


# Create the students table if it does not already exist
Base.metadata.create_all(bind=engine)

# ------------------------------------------------------------
# Pydantic Schemas
# ------------------------------------------------------------
class StudentCreate(BaseModel):
    name: str
    age: int
    course: str
    marks: float


class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    age: int
    course: str
    marks: float


# ------------------------------------------------------------
# Dependency (Database Session)
# ------------------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ------------------------------------------------------------
# Home Route
# ------------------------------------------------------------
@app.get("/")
def home():
    return {"message": "FastAPI Student Management System with SQLite DB"}


# ------------------------------------------------------------
# 1. CREATE STUDENT
# ------------------------------------------------------------
@app.post("/students", response_model=StudentResponse, status_code=201)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = StudentDB(
        name=student.name,
        age=student.age,
        course=student.course,
        marks=student.marks
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# ------------------------------------------------------------
# 2. READ ALL STUDENTS
# ------------------------------------------------------------
@app.get("/students")
def get_all_students(db: Session = Depends(get_db)):
    students = db.query(StudentDB).all()
    return {"count": len(students), "data": students}


# ------------------------------------------------------------
# 3. READ SINGLE STUDENT
# ------------------------------------------------------------
@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(StudentDB).filter(StudentDB.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# ------------------------------------------------------------
# 4. UPDATE STUDENT
# ------------------------------------------------------------
@app.put("/students/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    updated_student: StudentCreate,
    db: Session = Depends(get_db)
):
    student = db.query(StudentDB).filter(StudentDB.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = updated_student.name
    student.age = updated_student.age
    student.course = updated_student.course
    student.marks = updated_student.marks

    db.commit()
    db.refresh(student)

    return student


# ------------------------------------------------------------
# 5. DELETE STUDENT
# ------------------------------------------------------------
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(StudentDB).filter(StudentDB.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}


# ------------------------------------------------------------
# Run Server
# ------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("SMS_SQLite:app", host="127.0.0.1", port=8000, reload=True)
