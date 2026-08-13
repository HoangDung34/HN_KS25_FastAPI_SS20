from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from models.students import StudentModel
from models.classrooms import ClassroomModel
from schemas.schemas_student import StudentCreate

def get_student(student: StudentCreate, db: Session):
    check = db.query(ClassroomModel).filter(ClassroomModel.id==StudentModel.class_id).first()

    if check is None:
        raise HTTPException (
            status_code=status.HTTP_404_NOT_FOUND,
            detail='K tìm thấy lớp học'
        )
    
    check_2 = db.query(StudentModel).filter(StudentModel.student_code==student.student_code).first()

    if check_2:
        raise HTTPException (
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã không tồn tại"
        )
    
    new_student = StudentModel(
        status_code = student.student_code,
        full_name=student.full_name,
        email=student.email,
        class_id=student.class_id
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return new_student