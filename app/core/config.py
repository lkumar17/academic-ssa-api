from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Academic SSA API"
    SECRET_KEY: str = "replace-me-with-a-secure-random-string"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    SQLALCHEMY_DATABASE_URI: str = "postgresql://user:password@localhost:5432/school_db"

    class Config:
        env_file = ".env"


settings = Settings()
