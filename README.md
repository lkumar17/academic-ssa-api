# Academic SSA API

A FastAPI backend for a school management system.

## Features

- **Authentication**: JWT-based login/register
- **User Management**: Students, Teachers, Admins
- **Academic Structure**: Classrooms, Subjects
- **Tracking**: Attendance and Grades
- **API Docs**: Auto-generated Swagger/ReDoc

## Quick Start

1. Create a virtual environment (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # macOS/Linux
   .venv\Scripts\Activate    # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Initialize the database:
   ```bash
   python -m app.db.init_db
   ```

4. Run the app:
   ```bash
   uvicorn app.main:app --reload
   ```

5. Visit:
   - Swagger UI: `http://127.0.0.1:8000/docs`
   - ReDoc: `http://127.0.0.1:8000/redoc`

## Documentation

- [Setup Guide](docs/setup/setup.md) - Detailed setup instructions
- [API Endpoints](docs/api/endpoints.md) - Complete API reference
- [Database Models](docs/models/models.md) - Model descriptions
- [Database Planning](docs/database/database.md) - DB choices and setup
- [Changelog](docs/changelog.md) - Project changes

## Project Structure

- `app/main.py` - FastAPI application entrypoint.
- `app/api/v1/` - API routers.
- `app/models/` - SQLAlchemy models.
- `app/schemas/` - Pydantic schemas.
- `app/db/` - Database session and base.
- `app/core/` - Configuration and security utilities.
- `docs/` - Documentation files.
