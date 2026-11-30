"""Protocol for retrieving information from memory."""

from typing import Protocol


class Retriever[DataRepr, Information](Protocol):
    """Find information relevant to a retrieval request.

    ``DataRepr`` is the type of request; ``Information`` is the type returned.
    They may differ.
    """

    def retrieve(self, query: DataRepr) -> Information:
        """
        Return information relevant to the request.

        :param query: Request used to guide retrieval.
        :return: Retrieved information.
        """
        ...
