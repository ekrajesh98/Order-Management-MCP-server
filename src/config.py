from pydantic import AnyUrl, BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


def parse_cors(v: str | list[str]) -> list[str] | str:
    if isinstance(v, str) and not v.startswith("["):
        return [i.strip() for i in v.split(",")]
    elif isinstance(v, list | str):
        return v

    raise ValueError(v)


class AuthSettings(BaseModel):
    PUBLIC_KEY: str
    ENCRYPTION_ALGORITHM: str = "RS256"


class OrdersAPISettings(BaseModel):
    BASE_URL: AnyUrl


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_nested_delimiter="__",
        extra="ignore",
    )

    AUTH: AuthSettings
    ORDERS_API: OrdersAPISettings


settings = Settings()
