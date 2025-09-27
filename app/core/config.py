from decouple import config


class Settings:
    PROJECT_NAME: str = config("PROJECT_NAME", default="Data Converter API")
    DEBUG: bool = config("DEBUG", default=True, cast=bool)


settings = Settings()
