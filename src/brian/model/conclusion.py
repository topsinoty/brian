"""What a reasoner concludes before it is established as knowledge."""

from pydantic import BaseModel, ConfigDict, Field


class Conclusion(BaseModel):
    """Something concluded, what it rests on, why, and what it makes outdated.

    ``basis`` are the ids of the information and knowledge it rests on.
    ``supersedes`` are the ids of the information and knowledge it shows
    no longer hold.
    """

    model_config = ConfigDict(frozen=True)

    statement: str = Field(description="what is concluded, in one plain sentence")
    basis: tuple[str, ...] = Field(description="ids of the information and knowledge it rests on")
    reasoning: str = Field(description="why it is concluded")
    supersedes: tuple[str, ...] = Field(
        description="ids of the given information and knowledge it shows no longer hold; empty if none"
    )
