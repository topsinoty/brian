"""What Brian establishes from information and existing knowledge."""

from typing import NamedTuple


class Knowledge(NamedTuple):
    """A statement derived from information and existing knowledge.

    ``basis`` are the ids of the information and knowledge it was derived
    from; what derives it again is appended. ``reasoning`` is why it was
    derived, and ``reasoner`` is who derived it, keeping both open to
    evaluation. ``supersedes`` are the ids of the information and knowledge
    it shows no longer hold; they are kept, not removed, so the history of
    understanding is preserved.
    """

    id: str
    statement: str
    basis: tuple[str, ...]
    reasoning: str
    reasoner: str
    supersedes: tuple[str, ...]
