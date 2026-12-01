"""What Brian asks of a client."""

from typing import NamedTuple


class Request[Data, Encoding](NamedTuple):
    """A task, the encoding the answer must take, and the data to work on.

    ``Data`` is what the client works on; ``Encoding`` describes the answer
    Brian needs back.
    """

    task: str
    encoding: Encoding
    data: Data
