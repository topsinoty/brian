"""Data interpreted within a context."""

from pydantic import Field

from brian.model.derived_record import DerivedRecord
from brian.model.meaning import Meaning


class Information(DerivedRecord):
    """What was understood from experiences.

    ``basis`` are the ids of the experiences it was interpreted from,
    keeping what was encountered apart from what was understood while
    preserving the connection. A repeated experience is appended to
    ``basis``. ``id`` lets knowledge refer back to it.
    """

    basis: tuple[str, ...] = Field(description="ids of the experiences it was interpreted from")
    interpretation: Meaning
    interpreter: str
