from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models
from app.api import deps
from app.schemas.student import StudentCreate, StudentRead


router = APIRouter()


@router.post("/", response_model=StudentRead, status_code=status.HTTP_201_CREATED)
def create_student(
    student_in: StudentCreate, db: Session = Depends(deps.get_db)
) -> models.Student:
    db_student = models.Student(**student_in.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


@router.get("/", response_model=List[StudentRead])
def read_students(db: Session = Depends(deps.get_db)) -> List[models.Student]:
    return db.query(models.Student).all()


@router.get("/{student_id}", response_model=StudentRead)
def read_student(student_id: int, db: Session = Depends(deps.get_db)) -> models.Student:
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return student
