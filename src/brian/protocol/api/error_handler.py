"""An error handler is a role that decides what a caller receives when an operation fails."""

from typing import Protocol


class ErrorHandler[Response](Protocol):
    """
    An error handler is a role that decides what a caller receives when an
    operation fails.

    ``Response`` is the type the caller receives.
    """

    def handle(self, error: Exception) -> Response:
        """
        Decide what the caller receives for a failure.

        :param error: Error the operation raised.
        :return: What the caller receives instead of a result.
        """
        ...
