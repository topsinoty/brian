"""Protocol for interacting with Brian as a memory system."""

from typing import Protocol


class Brian[Data, DataRepr, Information](Protocol):
    """Receive data and retrieve information from memory.

    ``Data`` is the type of input to receive. ``DataRepr`` is the type used
    to express a retrieval request. ``Information`` is the type returned by
    retrieval. These types may differ.
    """

    def receive(self, *data: Data) -> None:
        """
        Receive one or more data items.

        :param data: Items to receive.
        :return: None.
        """
        ...

    def retrieve(self, query: DataRepr) -> Information:
        """
        Retrieve information relevant to a request.

        :param query: Request used to guide retrieval.
        :return: Retrieved information.
        """
        ...