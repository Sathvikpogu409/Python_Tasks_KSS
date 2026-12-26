"""
StudentHub MySQL API.
Uses the same /api/students contract as the original StudentHub interface.
"""
import os
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import create_engine, String, Integer, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker, Session

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:Sathvik%40123@127.0.0.1:3306/student_db"
)
engine = create_engine(DATABASE_URL, pool_pre_ping=True, pool_recycle=3600)
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

class StudentDB(Base):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(80), nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=False)
    department: Mapped[str] = mapped_column(String(80), nullable=False)
    gender: Mapped[str] = mapped_column(String(30), nullable=False)

class StudentInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name: str = Field(min_length=1, max_length=80)
    age: int = Field(ge=1, le=120)
    department: str = Field(min_length=1, max_length=80)
    gender: str

    @classmethod
    def validate_gender(cls, value):
        return value

app = FastAPI(title="StudentHub MySQL API", version="1.0.0")
app.add_middleware(
    CORSMiddleware, allow_origins=["http://127.0.0.1:5001", "http://localhost:5001"],
    allow_credentials=True, allow_methods=["*"], allow_headers=["*"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def as_dict(row):
    return {"id": row.id, "name": row.name, "age": row.age,
            "department": row.department, "gender": row.gender}

def validate_gender(data):
    if data.gender not in ("Male", "Female", "Other", "Prefer not to say"):
        raise HTTPException(status_code=400, detail="Choose a valid gender.")

@app.on_event("startup")
def startup():
    # The student_db database must exist in MySQL before this table can be created.
    Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "StudentHub MySQL API is running", "docs": "/docs"}

@app.get("/api/students")
def list_students(db: Session = Depends(get_db)):
    rows = db.scalars(select(StudentDB).order_by(StudentDB.id.desc())).all()
    return [as_dict(row) for row in rows]

@app.post("/api/students", status_code=201)
def create_student(data: StudentInput, db: Session = Depends(get_db)):
    validate_gender(data)
    row = StudentDB(name=data.name, age=data.age, department=data.department, gender=data.gender)
    db.add(row)
    db.commit()
    db.refresh(row)
    return as_dict(row)

@app.put("/api/students/{student_id}")
def update_student(student_id: int, data: StudentInput, db: Session = Depends(get_db)):
    validate_gender(data)
    row = db.get(StudentDB, student_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Student not found")
    row.name, row.age = data.name, data.age
    row.department, row.gender = data.department, data.gender
    db.commit()
    db.refresh(row)
    return as_dict(row)

@app.delete("/api/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    row = db.get(StudentDB, student_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(row)
    db.commit()
    return {"message": "Student deleted successfully"}


# Optional direct launch: useful when running this file with Python IDLE (F5).
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=False)
