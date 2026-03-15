from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models
from app.api import deps
from app.schemas.classroom import ClassroomCreate, ClassroomRead


router = APIRouter()


@router.post("/", response_model=ClassroomRead, status_code=status.HTTP_201_CREATED)
def create_classroom(
    classroom_in: ClassroomCreate, db: Session = Depends(deps.get_db)
) -> models.Classroom:
    db_classroom = models.Classroom(**classroom_in.dict())
    db.add(db_classroom)
    db.commit()
    db.refresh(db_classroom)
    return db_classroom


@router.get("/", response_model=List[ClassroomRead])
def read_classrooms(db: Session = Depends(deps.get_db)) -> List[models.Classroom]:
    return db.query(models.Classroom).all()


@router.get("/{classroom_id}", response_model=ClassroomRead)
def read_classroom(classroom_id: int, db: Session = Depends(deps.get_db)) -> models.Classroom:
    classroom = db.query(models.Classroom).filter(models.Classroom.id == classroom_id).first()
    if not classroom:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Classroom not found")
    return classroom
