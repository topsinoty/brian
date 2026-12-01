"""What a reasoner concludes before it is established as knowledge."""

from typing import NamedTuple


class Conclusion(NamedTuple):
    """Something concluded, what it rests on, and why.

    ``basis`` are the ids of the information and knowledge it rests on.
    """

    statement: str
    basis: tuple[str, ...]
    reasoning: str
