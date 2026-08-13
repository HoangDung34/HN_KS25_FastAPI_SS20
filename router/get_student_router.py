from fastapi import APIRouter , Depends ,status , HTTPException
from sqlalchemy.orm import Session
from database import get_db
from services.sget_tudent_service import get_all_students
from schemas.schemas_student import StudentResponse

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/", response_model=list[StudentResponse], status_code=status.HTTP_200_OK)
def get_list_students(db: Session=Depends(get_db)):
    check=get_all_students(db)

    return {
        "statusCode": 200,
        "message": "Lấy danh sách sinh viên thành công!",
        "data": check,
        "error": None,
        "path": "/students"
    }