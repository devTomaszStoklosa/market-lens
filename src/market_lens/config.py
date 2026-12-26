from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", env_ignore_empty=True,
        extra="ignore", str_strip_whitespace=True, hide_input_in_errors=True,
    )

    data_dir: Path = Field(Path("data"), validation_alias="MARKET_LENS_DATA_DIR", repr=False)
    edgar_identity: SecretStr | None = None
    ollama_model: str = Field("", repr=False)
    price_api_key: SecretStr | None = None
