from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models
from app.api import deps
from app.schemas.grade import GradeCreate, GradeRead


router = APIRouter()


@router.post("/", response_model=GradeRead, status_code=status.HTTP_201_CREATED)
def create_grade(
    grade_in: GradeCreate, db: Session = Depends(deps.get_db)
) -> models.Grade:
    grade = models.Grade(**grade_in.dict())
    db.add(grade)
    db.commit()
    db.refresh(grade)
    return grade


@router.get("/", response_model=List[GradeRead])
def read_grades(db: Session = Depends(deps.get_db)) -> List[models.Grade]:
    return db.query(models.Grade).all()


@router.get("/{grade_id}", response_model=GradeRead)
def read_grade(grade_id: int, db: Session = Depends(deps.get_db)) -> models.Grade:
    grade = db.query(models.Grade).filter(models.Grade.id == grade_id).first()
    if not grade:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Grade not found")
    return grade
