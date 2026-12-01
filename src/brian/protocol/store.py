"""Protocol for storing and retrieving information."""

from typing import Protocol

from brian.model.information import Information


class Store(Protocol):
    """Store and return experiences and information in a chosen form."""

class Store[Information](Protocol):
    """Store and return information in a chosen form.

    ``Information`` is the type accepted by :meth:`store` and returned by
    :meth:`fetch`.
    """

    def store(self, information: Information) -> None:
        """
        Preserve information for later access.

        :param information: Information to preserve.
        :return: None.
        """
        ...

    def fetch(self) -> tuple[Information, ...]:
        """
        Return information available from the store.

        :return: The available information as a tuple.
        """
        ...
