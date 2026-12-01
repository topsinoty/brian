"""Data interpreted within a context."""

from typing import NamedTuple

from brian.model.meaning import Meaning


class Information(NamedTuple):
    """What was understood from experiences.

    ``basis`` are the ids of the experiences it was interpreted from,
    keeping what was encountered apart from what was understood while
    preserving the connection. A repeated experience is appended to
    ``basis``. ``id`` lets knowledge refer back to it.
    """

    id: str
    basis: tuple[str, ...]
    interpretation: Meaning
    interpreter: str
