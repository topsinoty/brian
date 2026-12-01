"""Something information and knowledge are about."""

from typing import NamedTuple


class Entity(NamedTuple):
    """A thing that information and knowledge are about.

    ``basis`` are the ids of the information and knowledge that mention
    it. Each new mention is appended, so the entity collects what is known
    about it.
    """

    id: str
    name: str
    basis: tuple[str, ...]
