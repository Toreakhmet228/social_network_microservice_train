from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_PORT: int
    SECRET_KEY: str
    DATABASE_URL: str
    CLIENT_GOOGLE_ID: str
    CLIENT_GOOGLE_SECRET: str
    GOOGLE_REDIRECT_URI: str
    SMTP_PASSWORD: str
    SMTP_PORT: int
    SMTP_HOST: str
    SMTP_USER: str

    class Config:
        env_file = ".env.dev"  
        env_file_encoding = "utf-8"

settings = Settings()
