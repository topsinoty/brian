"""How entities relate."""

from typing import NamedTuple


class Relationship(NamedTuple):
    """A link of some kind from one entity to another.

    ``subject`` and ``target`` are entity ids. ``holds`` is when the link
    holds. ``basis`` are the ids of the information and knowledge it was
    related from.
    """

    id: str
    subject: str
    kind: str
    target: str
    holds: str
    basis: tuple[str, ...]
