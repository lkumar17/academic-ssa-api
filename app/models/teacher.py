from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    department = Column(String, nullable=True)
    hire_date = Column(String, nullable=True)

    user = relationship("User", back_populates="teacher_profile")
    classrooms = relationship("Classroom", back_populates="teacher")
    subjects = relationship("Subject", back_populates="teacher")
