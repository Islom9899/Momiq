from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Ilova sozlamalari: .env fayli yokiy muhit o'zgaruvchilaridan o'qiladi."""

    model_config = SettingsConfigDict(env_file=".env", env_prefix="MOMIQ_")

    app_name: str = "Momiq"
    # Mahsulot hayvonning yoshiga aniq mos kelsa, qo'shiladigan ball.
    age_match_bonus: int= 50

settings = Settings()