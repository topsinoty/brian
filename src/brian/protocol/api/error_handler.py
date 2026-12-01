"""Protocol for handling what failed."""

from typing import Protocol


class ErrorHandler[Item](Protocol):
    """Handle an error raised while working on an item.

    ``Item`` is the type of item that failed.
    """

    def handle(self, item: Item, error: Exception) -> None:
        """
        Handle an error.

        :param item: Item that was being worked on.
        :param error: Error that was raised.
        :return: None.
        """
        ...
