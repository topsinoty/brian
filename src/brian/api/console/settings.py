from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

PI = (
    "pi -p --no-tools --no-extensions --no-mcp --no-skills --no-prompt-templates --no-context-files --no-themes "
    "--no-session --offline --thinking off "
    "--system-prompt 'You are the client of a memory system. Answer every request with exactly one JSON object "
    "and nothing else.'"
)


class ConsoleSettings(BaseSettings):
    """
    Console settings are the configuration a console reads from its
    environment when it starts.

    ``memory`` is the file Brian keeps its records in. ``model_command``
    runs the model that does Brian's thinking.
    """

    model_config = SettingsConfigDict(env_prefix="BRIAN_", frozen=True)

    memory: Path = Path("memory.jsonl")
    model_command: str = PI
