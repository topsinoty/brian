"""Knowledge is a statement that Brian establishes from information and other knowledge."""

from pydantic import Field

from brian.model.derived_record import DerivedRecord


class Knowledge(DerivedRecord):
    """
    Knowledge is a statement that Brian establishes from information and
    other knowledge, with a traceable basis and reasoning.

    ``basis`` lists what it was derived from. ``reasoning`` says why it was
    established, and ``reasoner`` is the client that established it; both
    stay open to evaluation. ``supersedes`` lists the information and
    knowledge it shows no longer hold. Those are kept, not removed.
    """

    statement: str = Field(description="a plain sentence that states what Brian established")
    basis: tuple[str, ...] = Field(description="ids of the information and knowledge it was derived from")
    reasoning: str = Field(description="a sentence that says why it was established")
    reasoner: str
    supersedes: tuple[str, ...] = Field(description="ids of the information and knowledge it shows no longer hold")
