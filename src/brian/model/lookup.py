"""What Brian asks when exact matching is not enough."""

from pydantic import BaseModel, ConfigDict, Field


class Lookup(BaseModel):
    """A request, and the names of the entities Brian knows.

    A client is asked which of ``names`` the ``query`` is about.
    """

    model_config = ConfigDict(frozen=True)

    query: str = Field(description="the request")
    names: tuple[str, ...] = Field(description="names of the entities known")
