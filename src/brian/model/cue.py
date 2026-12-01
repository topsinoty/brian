"""Words that bring an entity to mind."""

from typing import NamedTuple


class Cue(NamedTuple):
    """An entity a request is about, and the words in it that point there.

    ``name`` is the entity's name; ``words`` are the words of the request
    that refer to it.
    """

    name: str
    words: tuple[str, ...]
