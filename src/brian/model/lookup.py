"""A lookup is a question paired with the names of the entities Brian knows."""

from pydantic import BaseModel, ConfigDict, Field


class Lookup(BaseModel):
    """
    A lookup is a question paired with the names of the entities Brian
    knows.

    A client says which of ``names`` the ``query`` refers to.
    """

    model_config = ConfigDict(frozen=True)

    query: str = Field(description="the question to match against the names")
    names: tuple[str, ...] = Field(description="names of the entities Brian knows")
