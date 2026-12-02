from pathlib import Path

from pydantic import AnyHttpUrl, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


def default_memory() -> Path:
    return Path.home() / ".brian" / "memory.jsonl"


class McpSettings(BaseSettings):
    """
    MCP settings are the configuration an MCP server reads from its
    environment when it starts.

    ``url`` is the address callers reach it at. ``host`` and ``port`` are
    where it listens. ``memory`` is the file Brian keeps its records in.
    ``github_client_id``, ``github_client_secret``, and ``owner`` let the
    owner sign in with GitHub. ``sleeper_model`` is the command that runs the
    model Brian relearns with while asleep, and is empty to keep Brian awake;
    ``sleep_interval`` is the seconds between relearning.
    """

    model_config = SettingsConfigDict(env_prefix="BRIAN_", frozen=True)

    url: AnyHttpUrl = Field(default="", validate_default=True)
    host: str = "127.0.0.1"
    port: int = 7337
    memory: Path = Field(default_factory=default_memory)
    github_client_id: str = Field(default="", min_length=1, validate_default=True)
    github_client_secret: SecretStr = Field(default=SecretStr(""), min_length=1, validate_default=True)
    owner: str = Field(default="", min_length=1, validate_default=True)
    sleeper_model: str = ""
    sleep_interval: float = 600
