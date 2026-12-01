"""Protocol for doing work in the background."""

from typing import Protocol


class Worker[Item](Protocol):
    """Accept items and work on them in the background.

    ``Item`` is the type of item worked on.
    """

    @property
    def pending(self) -> int:
        """
        Count the items not yet worked on.

        :return: The number of unfinished items.
        """
        ...

    def submit(self, item: Item) -> None:
        """
        Accept an item to work on, without waiting for it.

        :param item: Item to work on.
        :return: None.
        """
        ...
