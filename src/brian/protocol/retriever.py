"""Protocol for retrieving what is relevant from memory."""

from typing import Protocol

from brian.model.recollection import Recollection


class Retriever[Query](Protocol):
    """Recall what is relevant to a retrieval request.

    ``Query`` is the type of request.
    """

    def retrieve(self, query: Query) -> Recollection:
        """
        Recall what is relevant to the request.

        :param query: Request used to guide retrieval.
        :return: What is relevant, with its basis.
        """
        ...
