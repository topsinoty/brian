"""Protocol for delivering information to a recipient."""

from typing import Protocol


class Relayer[Information](Protocol):
    """Deliver information through a chosen channel.

    ``Information`` is the type of content passed to the recipient.
    """

    def relay(self, information: Information) -> None:
        """
        Deliver reviewed information to its recipient.

        :param information: Information to deliver.
        :return: None.
        """
        ...
