from fastapi import FastAPI, status
from app.schemas import EnrollmentCreate, EnrollmentResponse, StudentCoursesResponse

app = FastAPI(title="Course Management System")

@app.post("/enrollments", response_model=EnrollmentResponse, status_code=status.HTTP_201_CREATED)
def create_enrollment(payload: EnrollmentCreate):
    pass

@app.get("/students/{student_id}/courses", response_model=StudentCoursesResponse, status_code=status.HTTP_200_OK)
def get_student_courses(student_id: int):
    pass