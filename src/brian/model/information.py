"""Data interpreted within a context."""

from typing import NamedTuple


class Information[Interpretation](NamedTuple):
    """What was understood from an experience.

    ``Interpretation`` is what was understood. ``experience`` is the id of
    the experience it was interpreted from, keeping what was encountered
    apart from what was understood while preserving the connection.
    """

    experience: str
    interpretation: Interpretation
    interpreter: str
