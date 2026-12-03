
from fastapi import FastAPI

app = FastAPI(title="Student Routing API")


@app.get("/")
def home():
    return {"message": "Student Routing API"}


@app.get("/students/{student_id}")
def get_student(student_id: int):
    return {
        "student_id": student_id,
        "name": "Riya",
        "course": "MCA"
    }


@app.get("/students")
def list_students(limit: int = 2):
    all_students = [
        {"id": 1, "name": "Riya"},
        {"id": 2, "name": "Aman"},
        {"id": 3, "name": "Zoya"}
    ]

    return all_students[:limit]


@app.post("/students")
def create_student():
    return {"message": "Student created"}


@app.put("/students/{student_id}")
def update_student(student_id: int):
    return {
        "message": "Student updated",
        "student_id": student_id
    }


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    return {
        "message": "Student deleted",
        "student_id": student_id
    }
