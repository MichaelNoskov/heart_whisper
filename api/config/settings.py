from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    BACKEND_PORT: int
    FASTAPI_PORT: int

    CLICKHOUSE_HOST: str
    CLICKHOUSE_HTTP_PORT: int
    CLICKHOUSE_NATIVE_PORT: int
    CLICKHOUSE_USER: str
    CLICKHOUSE_PASSWORD: str

    class Config:
        env_file = ".env"


settings = Settings()
