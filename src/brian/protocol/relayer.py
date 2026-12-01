"""A relayer is a role that conveys a recollection to its recipient through a channel."""

from typing import Protocol

from brian.model.recollection import Recollection


class Relayer(Protocol):
    """
    A relayer is a role that conveys a recollection to its recipient
    through a channel.
    """

    def relay(self, recollection: Recollection) -> None:
        """
        Convey a reviewed recollection to its recipient.

        :param recollection: What was recalled.
        :return: None.
        """
        ...
