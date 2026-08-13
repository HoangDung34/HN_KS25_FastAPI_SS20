from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.schemas_student import StudentCreate, StudentResponse, StudentFullResponse
from services.create_student_service import get_student

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/", response_model= StudentFullResponse,status_code=status.HTTP_201_CREATED)
def add_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = get_student(student, db)

    return {
        "statusCode": 201,
        "message": "Thêm mới sinh viên thành công!",
        "data": new_student,
        "error": None,
        "path": "/students"
    }