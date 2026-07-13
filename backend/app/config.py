from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

INSECURE_SECRET_KEYS = {"", "change-me-in-production"}
MIN_SECRET_KEY_LENGTH = 32


class Settings(BaseSettings):
    database_url: str = "sqlite:///./finance_advisor.db"
    secret_key: str
    access_token_expire_minutes: int = 60
    seed_demo_data: bool = False

    model_config = SettingsConfigDict(env_file=".env")

    @field_validator("secret_key")
    @classmethod
    def _reject_insecure_secret_key(cls, value: str) -> str:
        if value in INSECURE_SECRET_KEYS:
            raise ValueError(
                "SECRET_KEY must be set to a strong, unique value. "
                'Generate one with: python -c "import secrets; print(secrets.token_urlsafe(32))"'
            )
        if len(value) < MIN_SECRET_KEY_LENGTH:
            raise ValueError(
                f"SECRET_KEY must be at least {MIN_SECRET_KEY_LENGTH} characters long."
            )
        return value


settings = Settings()
