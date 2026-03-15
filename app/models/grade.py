from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base


class Grade(Base):
    __tablename__ = "grades"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    term = Column(String, nullable=False)
    value = Column(String, nullable=False)
    comments = Column(String, nullable=True)

    student = relationship("Student", back_populates="grades")
    subject = relationship("Subject", back_populates="grades")
