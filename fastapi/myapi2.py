from fastapi import FastAPI,Path

app=FastAPI()

students={
    1:{
        "name":"Lokeswar",
        "age": 22,
        "course": "Btech"
    },
    2:{
        "name":"Loki",
        "age": 21,
        "course": "Btech"
    }
}
@app.get("/")
def index():
    return {"message": "Hello, Class!"}

@app.get("/students/{student_id}")
def get_student(student_id: int = Path(..., description="The ID of the student to retrieve")):
    return students[student_id]