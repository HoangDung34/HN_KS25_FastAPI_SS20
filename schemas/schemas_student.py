from pydantic import BaseModel, ConfigDict
from schemas_classroom import ClassroomResponse

class StudentCreate(BaseModel):
    student_code: str 
    full_name: str 
    email: str
    class_id: int 

class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str
    classroom: ClassroomResponse

    model_config = ConfigDict(from_attributes=True)

class StudentFullResponse(BaseModel):
    statusCode: int
    message: str
    data: StudentResponse = None
    error: str | None = None
    path: str