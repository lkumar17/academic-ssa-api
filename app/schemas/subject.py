from typing import Optional

from pydantic import BaseModel


class SubjectBase(BaseModel):
    name: str
    description: Optional[str] = None
    teacher_id: Optional[int] = None


class SubjectCreate(SubjectBase):
    pass


class SubjectRead(SubjectBase):
    id: int

    class Config:
        from_attributes = True
