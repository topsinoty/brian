"""What data means within a context."""

from pydantic import BaseModel, ConfigDict, Field


class Meaning(BaseModel):
    """What data states, the context it is read in, and what it leaves open.

    ``gaps`` are what is missing or ambiguous, kept rather than guessed.
    """

    model_config = ConfigDict(frozen=True)

    statement: str = Field(description="what the data states, in one plain sentence")
    context: str = Field(description="the situation or purpose the data is read in, not its format or packaging")
    gaps: tuple[str, ...] = Field(description="what is missing or ambiguous; empty if nothing is")
