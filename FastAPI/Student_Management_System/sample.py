
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI()

# Temporary storage for student records
students = []

# Student data model
class Student(BaseModel):
    name: str
    age: int
    course: str
    marks: float


# 1. Add a new student
@app.post("/students", status_code=201)
def add_student(student: Student):

    new_id = max([s["id"] for s in students], default=0) + 1

    new_student = {
        "id": new_id,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }

    students.append(new_student)

    return {"message": "Student added successfully"}


# 2. Get all students
@app.get("/students")
def get_all_students():
    return students


# 3. Get student by ID
@app.get("/students/{id}")
def get_student(id: int):

    for student in students:
        if student["id"] == id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 4. Update student details
@app.put("/students/{id}")
def update_student(id: int, updated_student: Student):

    for student in students:
        if student["id"] == id:

            student["name"] = updated_student.name
            student["age"] = updated_student.age
            student["course"] = updated_student.course
            student["marks"] = updated_student.marks

            return {"message": "Student updated successfully"}

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 5. Delete student
@app.delete("/students/{id}")
def delete_student(id: int):

    for student in students:
        if student["id"] == id:

            students.remove(student)

            return {"message": "Student deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
