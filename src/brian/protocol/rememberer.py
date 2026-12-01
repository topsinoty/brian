"""Protocol for preserving experiences and information in memory."""

from typing import Protocol

from brian.model.experience import Experience
from brian.model.information import Information


class Rememberer(Protocol):
    """Preserve what was encountered and what was understood from it."""

    def remember_experience(self, experience: Experience) -> None:
        """
        Remember an experience. Every experience is remembered.

        :param experience: Experience to remember.
        :return: None.
        """
        ...

    def remember_information(self, information: Information) -> None:
        """
        Consider information for memory after it has been interpreted.

        :param information: Information to consider for memory.
        :return: None.
        """
        ...
