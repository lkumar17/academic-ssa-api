from typing import Optional

from pydantic import BaseModel


class TeacherBase(BaseModel):
    user_id: int
    department: Optional[str] = None
    hire_date: Optional[str] = None


class TeacherCreate(TeacherBase):
    pass


class TeacherRead(TeacherBase):
    id: int

    class Config:
        from_attributes = True
