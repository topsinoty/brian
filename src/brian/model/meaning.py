"""A meaning is the content of an interpretation."""

from pydantic import BaseModel, ConfigDict, Field


class Meaning(BaseModel):
    """
    A meaning is the content of an interpretation: what data states, the
    context it is read in, and what it leaves open.

    ``gaps`` are what is missing or ambiguous. They are kept, not guessed.
    """

    model_config = ConfigDict(frozen=True)

    statement: str = Field(description="a plain sentence that states what the data says")
    context: str = Field(description="the situation the data is read in, not its format")
    gaps: tuple[str, ...] = Field(description="the parts of the meaning that are missing or ambiguous; empty if none are")
