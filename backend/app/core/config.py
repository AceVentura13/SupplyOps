from pydantic_settings import BaseSettings, SettingsConfigDict

class Setting(BaseSettings):
   app_name: str = "SupplyOps"
   database_url: str
   secret_ley = str

   model_config = SettingsConfigDict(
      evv_file= ".env",
      env_file_encoding= "utf-8",
      extra= "ignore"
   )

settings = Setting()