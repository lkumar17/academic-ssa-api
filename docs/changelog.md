# Changelog

This document tracks changes and updates to the Academic SSA API project.

## [Unreleased]

### Added
- **Project Scaffold**: Initial FastAPI project structure with core directories (`app/`, `docs/`, etc.)
- **Authentication**: JWT-based auth with register/login endpoints
- **Core Models**: Added SQLAlchemy models for User, Student, Teacher, Classroom, Subject, AttendanceRecord, Grade
- **Pydantic Schemas**: Created validation schemas for all models
- **CRUD Routers**: Implemented basic CRUD endpoints for all entities
- **Database Setup**: SQLite initialization and session management
- **Documentation**: Created docs in `docs/` folder with setup, models, API, and database guides

### Changed
- Updated dependencies for Pydantic v2 compatibility
- Fixed schema configs to use `from_attributes` instead of deprecated `orm_mode`

### Technical Details
- **Framework**: FastAPI with SQLAlchemy ORM
- **Database**: SQLite (default), with options for PostgreSQL/MySQL
- **Auth**: JWT tokens with bcrypt password hashing
- **Validation**: Pydantic schemas for request/response
- **Docs**: Auto-generated Swagger/ReDoc, plus manual docs in `docs/`

## Future Plans
- Add role-based permissions
- Implement more domain modules (Assignments, Announcements, etc.)
- Add Alembic migrations
- Enhance error handling and validation