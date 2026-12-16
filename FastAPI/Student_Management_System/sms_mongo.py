# ============================================================
# FastAPI STUDENT MANAGEMENT SYSTEM - MongoDB Atlas + MongoEngine
# Install required packages:
# py -m pip install fastapi uvicorn mongoengine pymongo certifi
# ============================================================

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from mongoengine import connect, Document, IntField, StringField, FloatField
import certifi

# FastAPI App
app = FastAPI()

# MongoDB Atlas Connection
# Replace these placeholders with your NEW Atlas credentials and cluster address.
MONGO_URL = "mongodb+srv://sathvikpogu21_db_user:Sathvik010904@cluster0.ocddmma.mongodb.net/todo_db?retryWrites=true&w=majority"

connect(host=MONGO_URL, tlsCAFile=certifi.where())


# MongoDB Model
class StudentDB(Document):
    id = IntField(primary_key=True)
    name = StringField(required=True)
    age = IntField(required=True)
    course = StringField(required=True)
    marks = FloatField(required=True)

    meta = {
        "collection": "students"
    }


# Pydantic Schema
class Student(BaseModel):
    name: str
    age: int
    course: str
    marks: float


# Home Route
@app.get("/")
def home():
    return {"message": "FastAPI + MongoDB Student Management System"}


# 1. ADD A NEW STUDENT
@app.post("/students", status_code=201)
def add_student(student: Student):

    # Generate the next student ID
    last_student = StudentDB.objects.order_by("-id").first()
    new_id = last_student.id + 1 if last_student else 1

    new_student = StudentDB(
        id=new_id,
        name=student.name,
        age=student.age,
        course=student.course,
        marks=student.marks
    )

    new_student.save()

    return {
        "message": "Student added successfully",
        "data": {
            "id": new_student.id,
            "name": new_student.name,
            "age": new_student.age,
            "course": new_student.course,
            "marks": new_student.marks
        }
    }


# 2. GET ALL STUDENTS
@app.get("/students")
def get_all_students():

    students = StudentDB.objects()
    data = []

    for student in students:
        data.append({
            "id": student.id,
            "name": student.name,
            "age": student.age,
            "course": student.course,
            "marks": student.marks
        })

    return {
        "count": len(data),
        "data": data
    }


# 3. GET STUDENT BY ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    student = StudentDB.objects(id=student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }


# 4. UPDATE STUDENT DETAILS
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    student = StudentDB.objects(id=student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.name = updated_student.name
    student.age = updated_student.age
    student.course = updated_student.course
    student.marks = updated_student.marks

    student.save()

    return {
        "message": "Student updated successfully"
    }


# 5. DELETE STUDENT
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    student = StudentDB.objects(id=student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.delete()

    return {
        "message": "Student deleted successfully"
    }
