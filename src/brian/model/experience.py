"""What Brian encounters."""

from typing import NamedTuple


class Experience[Data](NamedTuple):
    """Data as it was encountered, before any interpretation.

    ``Data`` is what was encountered. The experience also keeps where the
    data came from and when it was encountered. ``id`` lets information
    refer back to the experience it was interpreted from.
    """

    id: str
    data: Data
    source: str
    encountered_at: str
