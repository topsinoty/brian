"""A receiver is a role that accepts data into the memory workflow."""

from typing import Protocol


class Receiver[Data](Protocol):
    """
    A receiver is a role that accepts data into the memory workflow.

    ``Data`` is the type of data accepted.
    """

    def receive(self, *data: Data) -> None:
        """
        Receive one or more data items.

        :param data: Items supplied to the receiver.
        :return: None.
        """
        ...
