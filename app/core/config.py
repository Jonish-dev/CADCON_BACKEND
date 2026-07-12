# from pydantic_settings import BaseSettings, SettingsConfigDict


# class Settings(BaseSettings):
#     app_name: str
#     app_version: str

#     upload_dir: str
#     export_dir: str
#     log_dir: str

#     max_upload_size: int

#     model_config = SettingsConfigDict(
#         env_file=".env",
#         case_sensitive=False,
#     )


# settings = Settings()