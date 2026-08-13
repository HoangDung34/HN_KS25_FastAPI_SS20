from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class StudentModel(Base):
    __tablename__='students'

    id=Column(Integer, primary_key=True, autoincrement=True, index=True)
    student_code = Column(String(20), unique=True, nullable=False)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    class_id = Column(Integer, ForeignKey("classrooms.id"))

    classRooms = relationship("ClassroomModel", back_populates="student")