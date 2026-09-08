"""Loyiha sozlamalari — .env faylidan o'qiladi (pydantic-settings)."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Telegram
    bot_token: str
    staff_id: int

    # PostgreSQL (alohida qiymatlar yoki to'liq DATABASE_URL)
    database_url: str | None = None
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "postgres"
    db_password: str = "postgres"
    db_name: str = "shaharlararo"

    # Redis (ixtiyoriy) — FSM holatlarini saqlash uchun.
    # Berilmasa, MemoryStorage ishlatiladi.
    redis_url: str | None = None

    # Anti-flood: bir foydalanuvchi xabarlari orasidagi minimal interval (soniya).
    throttle_rate: float = 0.5

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def db_url(self) -> str:
        """SQLAlchemy async ulanish satri."""
        if self.database_url:
            return self.database_url
        return (
            f"postgresql+asyncpg://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )


settings = Settings()
