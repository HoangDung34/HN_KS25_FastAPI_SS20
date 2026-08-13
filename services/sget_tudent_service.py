from sqlalchemy.orm import Session, joinedload
from models.students import StudentModel

def get_all_students(db: Session):
    check = db.query(StudentModel).options(joinedload(StudentModel.classRooms)).all()

    return check