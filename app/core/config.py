from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str
    TZ: str
    DATABASE_URL: str

    API_SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 365

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
