from typing import Optional

from pydantic import BaseModel


class GradeBase(BaseModel):
    student_id: int
    subject_id: int
    term: str
    value: str
    comments: Optional[str] = None


class GradeCreate(GradeBase):
    pass


class GradeRead(GradeBase):
    id: int

    class Config:
        from_attributes = True
