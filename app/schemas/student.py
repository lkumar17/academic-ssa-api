from typing import Optional

from pydantic import BaseModel


class StudentBase(BaseModel):
    user_id: int
    grade: Optional[str] = None
    enrollment_date: Optional[str] = None


class StudentCreate(StudentBase):
    pass


class StudentRead(StudentBase):
    id: int

    class Config:
        from_attributes = True
