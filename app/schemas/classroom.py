from typing import Optional

from pydantic import BaseModel


class ClassroomBase(BaseModel):
    name: str
    section: Optional[str] = None
    teacher_id: Optional[int] = None


class ClassroomCreate(ClassroomBase):
    pass


class ClassroomRead(ClassroomBase):
    id: int

    class Config:
        from_attributes = True
