"""A meaning is the content of an interpretation."""

from pydantic import BaseModel, ConfigDict, Field


class Meaning(BaseModel):
    """
    A meaning is the content of an interpretation: what data states, the
    context it is read in, and what it leaves open.

    ``gaps`` are what is missing or ambiguous. They are kept, not guessed.
    """

    model_config = ConfigDict(frozen=True)

    statement: str = Field(description="what the data says, in one plain sentence")
    context: str = Field(description="the situation the data is read in, not its format")
    gaps: tuple[str, ...] = Field(description="what is missing or unclear; empty if nothing is")
