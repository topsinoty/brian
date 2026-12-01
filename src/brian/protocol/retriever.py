"""A retriever is a role that recalls what is relevant to a query."""

from typing import Protocol

from brian.model.recollection import Recollection


class Retriever[Query](Protocol):
    """
    A retriever is a role that recalls what is relevant to a query.

    ``Query`` is the type of query.
    """

    def retrieve(self, query: Query) -> Recollection:
        """
        Recall what is relevant to the request.

        :param query: Request used to guide retrieval.
        :return: What is relevant, with its basis.
        """
        ...
