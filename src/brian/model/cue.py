"""A cue is a reference in a question to a known entity."""

from pydantic import BaseModel, ConfigDict, Field


class Cue(BaseModel):
    """
    A cue is a reference in a question to a known entity.

    ``name`` is the entity's name. ``words`` are the words of the question
    that refer to it.
    """

    model_config = ConfigDict(frozen=True)

    name: str = Field(description="the name of a known entity the question is about")
    words: tuple[str, ...] = Field(description="the words in the question that refer to it")
