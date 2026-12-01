"""What Brian establishes from information."""

from typing import NamedTuple


class Knowledge[Content](NamedTuple):
    """What was established from information, with its basis and reasoning.

    ``Content`` is what was established. ``basis`` are the ids of the
    information it was established from; information that establishes it
    again is appended. ``reasoning`` is why it was established, and
    ``reasoner`` is who established it, keeping both open to evaluation.
    """

    id: str
    content: Content
    basis: tuple[str, ...]
    reasoning: str
    reasoner: str
