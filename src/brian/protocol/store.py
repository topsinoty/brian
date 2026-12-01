"""Protocol for storing and retrieving experiences and information."""

from typing import Protocol

from brian.model.experience import Experience
from brian.model.information import Information


class Store(Protocol):
    """Store and return experiences and information in a chosen form."""

    def store_experience(self, experience: Experience) -> None:
        """
        Preserve an experience for later access.

        :param experience: Experience to preserve.
        :return: None.
        """
        ...

    def fetch_experiences(self) -> tuple[Experience, ...]:
        """
        Return experiences available from the store.

        :return: The available experiences as a tuple.
        """
        ...

    def store_information(self, information: Information) -> None:
        """
        Preserve information for later access.

        :param information: Information to preserve.
        :return: None.
        """
        ...

    def fetch_information(self) -> tuple[Information, ...]:
        """
        Return information available from the store.

        :return: The available information as a tuple.
        """
        ...
