"""Data interpreted within a context."""

from typing import NamedTuple


class Information[Interpretation](NamedTuple):
    """What was understood from experiences.

    ``Interpretation`` is what was understood. ``basis`` are the ids of the
    experiences it was interpreted from, keeping what was encountered apart
    from what was understood while preserving the connection. A repeated
    experience is appended to ``basis``. ``id`` lets knowledge refer back
    to it.
    """

    id: str
    basis: tuple[str, ...]
    interpretation: Interpretation
    interpreter: str
