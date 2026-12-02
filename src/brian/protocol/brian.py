"""A Brian is a memory system that receives data, retrieves what is relevant to a query, and relearns what has changed around it."""

from typing import Protocol

from brian.model.recollection import Recollection


class Brian[Data, Query](Protocol):
    """
    A Brian is a memory system that receives data, retrieves what is
    relevant to a query, and relearns what has changed around it.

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
    def relearn(self, limit: int) -> int:
        """
        Reconsider what Brian holds where what surrounds it has changed.

        :param limit: Most information to reconsider at once.
        :return: How much information was reconsidered.
        """
        ...
