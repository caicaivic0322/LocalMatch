import secrets
from functools import lru_cache
from typing import List

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "localmatch"
    environment: str = "local"
    database_url: str
    redis_url: str
    minio_endpoint: str
    minio_access_key: str
    minio_secret_key: str
    minio_bucket: str = "media"
    jwt_private_key_path: str
    jwt_public_key_path: str
    jwt_refresh_exp_minutes: int = 10080
    jwt_access_exp_minutes: int = 15
    rate_limit_request_code: int = 5
    rate_limit_window_seconds: int = 600
    origin_whitelist: str = "http://localhost:3000"
    allowed_hosts: List[str] = ["*"]
    otel_exporter_otlp_endpoint: str | None = None
    prometheus_multiproc_dir: str | None = None
    content_moderation_endpoint: str | None = None

    class Config:
        env_file = (".env", ".env.local", ".env.dev")
        env_file_encoding = "utf-8"

    @property
    def allowed_origins(self) -> List[str]:
        origins: List[str] = []
        for item in self.origin_whitelist.split(","):
            trimmed = item.strip()
            if trimmed:
                origins.append(trimmed)
        return origins or ["*"]

    @staticmethod
    def request_id_factory() -> str:
        return secrets.token_hex(8)


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
