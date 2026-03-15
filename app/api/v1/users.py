from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models
from app.api import deps
from app.schemas.user import UserRead


router = APIRouter()


@router.get("/me", response_model=UserRead)
def read_current_user(current_user: models.User = Depends(deps.get_current_user)) -> models.User:
    return current_user


@router.get("/", response_model=List[UserRead])
def read_users(db: Session = Depends(deps.get_db)) -> List[models.User]:
    return db.query(models.User).all()
