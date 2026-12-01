"""What Brian asks of a client."""

from typing import NamedTuple


class Request[Data](NamedTuple):
    """A task and the data to work on.

    ``Data`` is what the client works on.
    """

    task: str
    data: Data
