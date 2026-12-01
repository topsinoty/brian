"""Protocol for conveying what was recalled to a recipient."""

from typing import Protocol

from brian.model.recollection import Recollection


class Relayer(Protocol):
    """Convey a recollection through a chosen channel."""

    def relay(self, recollection: Recollection) -> None:
        """
        Convey a reviewed recollection to its recipient.

        :param recollection: What was recalled.
        :return: None.
        """
        ...
