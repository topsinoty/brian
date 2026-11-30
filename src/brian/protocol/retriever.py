"""Protocol for finding information in a store."""

from typing import Protocol


class Retriever[Query](Protocol):
    """Use a query to find relevant information.

    ``Query`` is the type of request accepted by the retrieval process.
    """

    def retrieve(self, query: Query) -> None:
        """
        Find information relevant to a query.

        :param query: The request used to guide retrieval.
        :return: None.
        """
        ...
