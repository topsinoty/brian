"""A Brian is a memory system that receives data and retrieves what is relevant to a query."""

from typing import Protocol

from brian.model.recollection import Recollection


class Brian[Data, Query](Protocol):
    """
    A Brian is a memory system that receives data and retrieves what is
    relevant to a query.

    ``Data`` is the type of data received. ``Query`` is the type of query;
    it may differ from ``Data``.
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