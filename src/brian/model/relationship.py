"""How entities relate."""

from typing import NamedTuple


class Relationship(NamedTuple):
    """A link of some kind from one entity to another.

    ``subject`` and ``target`` are entity names. ``holds`` is when the
    link holds.
    """

    subject: str
    kind: str
    target: str
    holds: str
