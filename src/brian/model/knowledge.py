"""What Brian establishes from information and existing knowledge."""

from pydantic import Field

from brian.model.derived_record import DerivedRecord


class Knowledge(DerivedRecord):
    """A statement derived from information and existing knowledge.

    ``basis`` are the ids of the information and knowledge it was derived
    from; what derives it again is appended. ``reasoning`` is why it was
    derived, and ``reasoner`` is who derived it, keeping both open to
    evaluation. ``supersedes`` are the ids of the information and knowledge
    it shows no longer hold; they are kept, not removed, so the history of
    understanding is preserved.
    """

    statement: str = Field(description="what is known, in one plain sentence")
    basis: tuple[str, ...] = Field(description="ids of the information and knowledge it was derived from")
    reasoning: str = Field(description="why it was derived")
    reasoner: str
    supersedes: tuple[str, ...] = Field(description="ids of the information and knowledge it shows no longer hold")
