"""What a reasoner concludes before it is established as knowledge."""

from typing import NamedTuple


class Conclusion(NamedTuple):
    """Something concluded, what it rests on, why, and what it makes outdated.

    ``basis`` are the ids of the information and knowledge it rests on.
    ``supersedes`` are the ids of the information and knowledge it shows
    no longer hold.
    """

    statement: str
    basis: tuple[str, ...]
    reasoning: str
    supersedes: tuple[str, ...]
