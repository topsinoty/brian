"""What data means within a context."""

from typing import NamedTuple


class Meaning(NamedTuple):
    """What data states, the context it is read in, and what it leaves open.

    ``gaps`` are what is missing or ambiguous, kept rather than guessed.
    """

    statement: str
    context: str
    gaps: tuple[str, ...]
