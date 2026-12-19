from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL



class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    app_name: str = "Job Tracker"

    #Database Details
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432

    SECRET_KEY: str
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7

    @property
    def database_url(self) -> URL:
        database_url = URL.create(
            drivername= "postgresql+asyncpg",
            username= self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD,
            host=self.POSTGRES_HOST,
            port=self.POSTGRES_PORT,
            database=self.POSTGRES_DB
        )
        return database_url

#read and check all settings
settings = Settings()