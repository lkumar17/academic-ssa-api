from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models
from app.api import deps
from app.schemas.teacher import TeacherCreate, TeacherRead


router = APIRouter()


@router.post("/", response_model=TeacherRead, status_code=status.HTTP_201_CREATED)
def create_teacher(
    teacher_in: TeacherCreate, db: Session = Depends(deps.get_db)
) -> models.Teacher:
    db_teacher = models.Teacher(**teacher_in.dict())
    db.add(db_teacher)
    db.commit()
    db.refresh(db_teacher)
    return db_teacher


@router.get("/", response_model=List[TeacherRead])
def read_teachers(db: Session = Depends(deps.get_db)) -> List[models.Teacher]:
    return db.query(models.Teacher).all()


@router.get("/{teacher_id}", response_model=TeacherRead)
def read_teacher(teacher_id: int, db: Session = Depends(deps.get_db)) -> models.Teacher:
    teacher = db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Teacher not found")
    return teacher
