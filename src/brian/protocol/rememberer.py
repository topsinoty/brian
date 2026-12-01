"""Protocol for processing information for memory."""

from typing import Protocol

from brian.model.information import Information

class Rememberer(Protocol):
    """Preserve what was encountered and what was understood from it."""

    ``Information`` is the representation handled by the remembering process;
    it need not be the same type as the original data.
    """

    def remember(self, information: Information) -> None:
        """
        Consider information for storage after it has been validated.

        :param information: Information to consider for memory.
        :return: None.
        """
        ...
