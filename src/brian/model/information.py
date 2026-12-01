"""Information is data interpreted within a context."""

from pydantic import Field

from brian.model.derived_record import DerivedRecord
from brian.model.meaning import Meaning


class Information(DerivedRecord):
    """
    Information is data interpreted within a context.

    ``interpretation`` is its meaning. ``basis`` lists the experiences it was
    interpreted from; when the same data is encountered again, that
    experience is added. ``interpreter`` is the client that interpreted it.
    """

    basis: tuple[str, ...] = Field(description="ids of the experiences it was interpreted from")
    interpretation: Meaning
    interpreter: str
