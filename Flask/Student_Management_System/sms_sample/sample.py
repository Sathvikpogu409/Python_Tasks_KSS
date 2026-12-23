from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Student Management System API")

class Student(BaseModel):
    name: str = Field(..., min_length=1)
    age: int = Field(..., ge=1)
    course: str = Field(..., min_length=1)
    marks: float = Field(..., ge=0, le=100)

students = []
student_id_counter = 1

@app.post("/students", status_code=201)
def add_student(student: Student):
    global student_id_counter

    new_student = {
        "id": student_id_counter,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }
    students.append(new_student)
    student_id_counter += 1
    return {"message": "Student added successfully", "data": new_student}

@app.get("/students")
def get_all_students():
    return students

@app.get("/students/{id}")
def get_student(id: int):
    for student in students:
        if student["id"] == id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{id}")
def update_student(id: int, updated_student: Student):
    for student in students:
        if student["id"] == id:
            student.update(updated_student.model_dump())
            return {"message": "Student updated successfully", "data": student}
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{id}")
def delete_student(id: int):
    for index, student in enumerate(students):
        if student["id"] == id:
            students.pop(index)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")
