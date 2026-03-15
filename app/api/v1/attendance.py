from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models
from app.api import deps
from app.schemas.attendance import AttendanceCreate, AttendanceRead


router = APIRouter()


@router.post("/", response_model=AttendanceRead, status_code=status.HTTP_201_CREATED)
def create_attendance(
    attendance_in: AttendanceCreate, db: Session = Depends(deps.get_db)
) -> models.AttendanceRecord:
    record = models.AttendanceRecord(**attendance_in.dict())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/", response_model=List[AttendanceRead])
def read_attendance_records(db: Session = Depends(deps.get_db)) -> List[models.AttendanceRecord]:
    return db.query(models.AttendanceRecord).all()


@router.get("/{record_id}", response_model=AttendanceRead)
def read_attendance(record_id: int, db: Session = Depends(deps.get_db)) -> models.AttendanceRecord:
    record = db.query(models.AttendanceRecord).filter(models.AttendanceRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Attendance record not found")
    return record
