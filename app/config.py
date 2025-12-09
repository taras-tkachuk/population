import os


class Settings:
    def __init__(self) -> None:
        self.database_url = os.environ.get(
            "DATABASE_URL", "postgresql://population:population@localhost:5432/population"
        )
        self.source = os.environ.get("SOURCE", "wiki").lower()


settings = Settings()

