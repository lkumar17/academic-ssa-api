from fastapi import FastAPI

from app.api.v1 import (
    auth,
    attendance,
    classrooms,
    grades,
    students,
    subjects,
    teachers,
    users,
)
from app.db.session import SessionLocal


def create_app() -> FastAPI:
    app = FastAPI(title="Academic SSA API")

    app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
    app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
    app.include_router(students.router, prefix="/api/v1/students", tags=["students"])
    app.include_router(teachers.router, prefix="/api/v1/teachers", tags=["teachers"])
    app.include_router(classrooms.router, prefix="/api/v1/classrooms", tags=["classrooms"])
    app.include_router(subjects.router, prefix="/api/v1/subjects", tags=["subjects"])
    app.include_router(attendance.router, prefix="/api/v1/attendance", tags=["attendance"])
    app.include_router(grades.router, prefix="/api/v1/grades", tags=["grades"])

    return app


app = create_app()
