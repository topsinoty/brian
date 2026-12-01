"""Something information and knowledge are about."""

from typing import NamedTuple


class Entity(NamedTuple):
    """A thing that information and knowledge are about.

    ``basis`` are the ids of the information and knowledge that mention
    it. Each new mention is appended, so the entity collects what is known
    about it. ``cues`` are words that bring it to mind besides its name;
    they are added when it is related and when it is recalled by meaning,
    so it is found more directly over time.
    """

    id: str
    name: str
    basis: tuple[str, ...]
    cues: tuple[str, ...]
