"""What a reasoner concludes before it is established as knowledge."""

from typing import NamedTuple


class Conclusion[Content](NamedTuple):
    """Something concluded and why.

    ``Content`` is what was concluded; ``reasoning`` is why.
    """

    content: Content
    reasoning: str
