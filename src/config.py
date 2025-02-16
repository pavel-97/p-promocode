from typing import Literal, Annotated

from pydantic import AnyHttpUrl, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # testing
    MODE: Literal["DEV", "TEST", "PROD"]

    # logging
    LOG_LEVEL: Literal["DEBUG", "INFO"]

    CORS_ORIGINS: Annotated[
        list[AnyHttpUrl], Field(validation_alias="CORS_ORIGINS")
    ]

    # db params
    POSTGRES_USER: str
    POSTGRES_DB: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str

    # db test params
    POSTGRES_USER_TEST: str
    POSTGRES_DB_TEST: str
    POSTGRES_PASSWORD_TEST: str
    POSTGRES_HOST_TEST: str

    # GlitchTip
    GLITCHTIP_DSN: str

    # timestamp for promocode
    WAITING_TIME_DAY: int

    APPLICATION_NAME: str = "promocode"

    # .env file
    model_config = SettingsConfigDict(env_file=".env")

    @property
    def database_url(self):
        return (
            f"postgresql+asyncpg://"
            f"{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}/{self.POSTGRES_DB}"
        )

    @property
    def database_test_url(self):
        return (
            f"postgresql+asyncpg://"
            f"{self.POSTGRES_USER_TEST}:{self.POSTGRES_PASSWORD_TEST}"
            f"@{self.POSTGRES_HOST_TEST}/{self.POSTGRES_DB_TEST}"
        )

    @property
    def waiting_time(self):
        return self.WAITING_TIME_DAY * 24 * 3600


settings = Settings()
