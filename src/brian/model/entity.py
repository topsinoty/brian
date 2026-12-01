"""Something knowledge is about."""

from typing import NamedTuple


class Entity(NamedTuple):
    """A thing that knowledge is about.

    ``knowledge`` are the ids of the knowledge about it. Each new piece of
    knowledge is appended, so the entity collects what is known about it.
    """

    id: str
    name: str
    knowledge: tuple[str, ...]
