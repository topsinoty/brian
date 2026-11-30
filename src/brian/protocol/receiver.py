"""Protocol for accepting data from a source."""

from typing import Protocol


class Receiver[Data](Protocol):
    """Accept data and pass it into the memory workflow.

    ``Data`` is the type of item supplied by the source
    """

    def receive(self, *data: Data) -> None:
        """
        Receive one or more data items.

        :param data: Items supplied to the receiver.
        :return: None.
        """
        ...
