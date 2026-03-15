from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models
from app.api import deps
from app.schemas.subject import SubjectCreate, SubjectRead


router = APIRouter()


@router.post("/", response_model=SubjectRead, status_code=status.HTTP_201_CREATED)
def create_subject(
    subject_in: SubjectCreate, db: Session = Depends(deps.get_db)
) -> models.Subject:
    db_subject = models.Subject(**subject_in.dict())
    db.add(db_subject)
    db.commit()
    db.refresh(db_subject)
    return db_subject


@router.get("/", response_model=List[SubjectRead])
def read_subjects(db: Session = Depends(deps.get_db)) -> List[models.Subject]:
    return db.query(models.Subject).all()


@router.get("/{subject_id}", response_model=SubjectRead)
def read_subject(subject_id: int, db: Session = Depends(deps.get_db)) -> models.Subject:
    subject = db.query(models.Subject).filter(models.Subject.id == subject_id).first()
    if not subject:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Subject not found")
    return subject
