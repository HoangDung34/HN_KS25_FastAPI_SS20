from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from database import Base

class ClassroomModel(Base):
    __tablename__='classrooms'

    id=Column(Integer, primary_key=True, autoincrement=True, index=True)
    class_code=Column(String(10), unique=True, nullable=False)
    class_name=Column(String(50), nullable=False)

    student = relationship("studentModel", back_populates="classRooms")
