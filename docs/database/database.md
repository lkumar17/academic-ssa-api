# Database Planning

This document outlines the database choices and setup for the Academic SSA API.

## Current Setup

- **ORM**: SQLAlchemy
- **Database**: SQLite (default for development)
- **File**: `app.db` (created in project root)

## Recommended Databases

### Development: SQLite

- **Pros**:
  - Zero configuration
  - File-based, easy to backup
  - Good for prototyping and local testing

- **Cons**:
  - Not suitable for concurrent writes
  - Limited scalability

- **Usage**:
  - Default in `app/core/config.py`
  - Initialize with `python -m app.db.init_db`

### Production: PostgreSQL

- **Pros**:
  - Robust, ACID compliant
  - Excellent concurrency support
  - Advanced features (JSON, full-text search, indexing)
  - Strong SQLAlchemy integration

- **Cons**:
  - Requires server setup
  - More complex configuration

- **Setup**:
  1. Install PostgreSQL
  2. Create database: `createdb school_db`
  3. Update `SQLALCHEMY_DATABASE_URI` in `app/core/config.py`:
     ```
     SQLALCHEMY_DATABASE_URI: str = "postgresql://user:password@localhost:5432/school_db"
     ```
  4. Install psycopg2: `pip install psycopg2-binary`

### Alternative: MySQL / MariaDB

- **Pros**:
  - Widely used
  - Good performance
  - MariaDB is fully open-source

- **Cons**:
  - Less advanced features than PostgreSQL

- **Setup**:
  1. Install MySQL/MariaDB
  2. Create database
  3. Update URI: `mysql+pymysql://user:pass@localhost:3306/school_db`
  4. Install PyMySQL: `pip install pymysql`

## Migrations

For production, use Alembic for schema migrations:

1. Install Alembic: `pip install alembic`
2. Initialize: `alembic init alembic`
3. Configure `alembic.ini` and `alembic/env.py`
4. Create migrations: `alembic revision --autogenerate -m "Initial migration"`
5. Apply: `alembic upgrade head`

## Notes

- Always backup data before migrations
- Test migrations on a copy of production data
- Use environment variables for sensitive connection details