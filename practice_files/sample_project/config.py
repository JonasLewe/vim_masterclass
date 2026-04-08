"""Configuration management for the data pipeline."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

import yaml


@dataclass
class PipelineConfig:
    """Main configuration for the data pipeline."""

    source_path: str
    output_path: str
    batch_size: int = 1000
    max_retries: int = 3
    log_level: str = "INFO"
    database_url: str = ""
    api_endpoint: str = ""
    timeout: int = 30
    enable_caching: bool = True
    cache_ttl: int = 3600


@dataclass
class DatabaseConfig:
    """Database connection configuration."""

    host: str
    port: int
    database: str
    username: str
    password: str
    pool_size: int = 5

    @property
    def connection_string(self) -> str:
        return (
            f"postgresql://{self.username}:{self.password}"
            f"@{self.host}:{self.port}/{self.database}"
        )


@dataclass
class AWSConfig:
    """AWS service configuration."""

    region: str
    bucket_name: str
    access_key: str
    secret_key: str
    endpoint_url: Optional[str] = None

    def get_s3_uri(self, key: str) -> str:
        return f"s3://{self.bucket_name}/{key}"


def load_config(path: str) -> PipelineConfig:
    """Load pipeline configuration from a YAML file.

    Args:
        path: Path to the YAML configuration file.

    Returns:
        A PipelineConfig instance populated from the file.

    Raises:
        FileNotFoundError: If the config file does not exist.
        yaml.YAMLError: If the file contains invalid YAML.
    """
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {path}")

    with open(config_path, "r") as fh:
        raw = yaml.safe_load(fh)

    if raw is None:
        raise ValueError(f"Empty configuration file: {path}")

    return PipelineConfig(**raw)


def validate_config(config: PipelineConfig) -> list[str]:
    """Validate a pipeline configuration and return a list of errors.

    Args:
        config: The PipelineConfig instance to validate.

    Returns:
        A list of error message strings. An empty list means the config is valid.
    """
    errors: list[str] = []

    if not config.source_path:
        errors.append("source_path is required")

    if not config.output_path:
        errors.append("output_path is required")

    if config.batch_size <= 0:
        errors.append("batch_size must be a positive integer")

    if config.max_retries < 0:
        errors.append("max_retries cannot be negative")

    if config.timeout <= 0:
        errors.append("timeout must be a positive integer")

    if config.cache_ttl < 0:
        errors.append("cache_ttl cannot be negative")

    valid_log_levels = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
    if config.log_level.upper() not in valid_log_levels:
        errors.append(f"log_level must be one of {valid_log_levels}")

    return errors
