"""Protocol for processing information for memory."""

from typing import Protocol


class Rememberer[Information](Protocol):
    """Process information that may be added to memory.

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
