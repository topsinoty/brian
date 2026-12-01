"""Protocol for delivering information to a recipient."""

from typing import Protocol

from brian.model.information import Information


class Relayer(Protocol):
    """Deliver information through a chosen channel."""

    def relay(self, information: Information) -> None:
        """
        Deliver reviewed information to its recipient.

        :param information: Information to deliver.
        :return: None.
        """
        ...
