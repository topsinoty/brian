"""Protocol for retrieving information from memory."""

from typing import Protocol

from brian.model.information import Information


class Retriever[DataRepr](Protocol):
    """Find information relevant to a retrieval request.

    ``DataRepr`` is the type of request.
    """

    def retrieve(self, query: DataRepr) -> Information:
        """
        Return information relevant to the request.

        :param query: Request used to guide retrieval.
        :return: Retrieved information.
        """
        ...
