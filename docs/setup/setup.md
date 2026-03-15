# Setup Guide

This guide covers how to set up and run the Academic SSA API locally.

## Prerequisites

- Python 3.8+
- pip (Python package installer)

## Installation

1. Clone the repository (if applicable) or navigate to the project directory.

2. Create a virtual environment (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # macOS/Linux
   .venv\Scripts\Activate     # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Initialize the database:
   ```bash
   python -m app.db.init_db
   ```

## Running the Application

1. Start the FastAPI server:
   ```bash
   uvicorn app.main:app --reload
   ```

2. Open your browser and go to:
   - Swagger UI: `http://127.0.0.1:8000/docs`
   - ReDoc: `http://127.0.0.1:8000/redoc`

## Configuration

- Environment variables can be set in a `.env` file.
- Default database is SQLite (`app.db`).
- For production, update `SQLALCHEMY_DATABASE_URI` in `app/core/config.py`.

## Troubleshooting

- If you encounter import errors, ensure all dependencies are installed.
- For database issues, check the SQLite file or connection string.