"""Words that bring an entity to mind."""

from pydantic import BaseModel, ConfigDict, Field


class Cue(BaseModel):
    """An entity a request is about, and the words in it that point there.

    ``name`` is the entity's name; ``words`` are the words of the request
    that refer to it.
    """

    model_config = ConfigDict(frozen=True)

    name: str = Field(description="a known entity name the request is about")
    words: tuple[str, ...] = Field(description="the words of the request that refer to it")
