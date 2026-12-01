"""What Brian asks when exact matching is not enough."""

from typing import NamedTuple


class Lookup(NamedTuple):
    """A request, and the names of the entities Brian knows.

    A client is asked which of ``names`` the ``query`` is about.
    """

    query: str
    names: tuple[str, ...]
