"""A conclusion is a statement a reasoner proposes, before Brian accepts it as knowledge."""

from pydantic import BaseModel, ConfigDict, Field


class Conclusion(BaseModel):
    """
    A conclusion is a statement a reasoner proposes, with its basis and
    reasoning, before Brian accepts it as knowledge.

    ``basis`` lists the information and knowledge it rests on.
    ``supersedes`` lists the information and knowledge it shows no longer
    hold.
    """

    model_config = ConfigDict(frozen=True)

    statement: str = Field(description="a plain sentence that states what is concluded")
    basis: tuple[str, ...] = Field(description="ids of the information and knowledge it is based on")
    reasoning: str = Field(description="a sentence that says why the conclusion follows")
    supersedes: tuple[str, ...] = Field(
        description="ids of the given information and knowledge it shows no longer hold; empty if none"
    )
