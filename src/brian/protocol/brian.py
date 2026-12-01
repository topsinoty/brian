"""Protocol for interacting with Brian as a memory system."""

from typing import Protocol

from brian.model.recollection import Recollection


class Brian[Data, Query](Protocol):
    """Receive data and recall what is relevant from memory.

    ``Data`` is the type of input to receive. ``Query`` is the type used
    to express a retrieval request. These types may differ.
    """

    def receive(self, *data: Data) -> None:
        """
        Receive one or more data items.

        :param data: Items to receive.
        :return: None.
        """
        ...

    def retrieve(self, query: Query) -> Recollection:
        """
        Recall what is relevant to a request.

        :param query: Request used to guide retrieval.
        :return: What is relevant, with its basis.
        """
        ...