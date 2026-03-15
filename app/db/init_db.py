from app.db.session import engine
from app.db.base import Base

# Ensure all model modules are imported so SQLAlchemy can register them
from app import models  # noqa: F401


def init_db() -> None:
    """Create database tables."""
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Database initialized")
