"""An error handler is a role that decides what a caller receives when an operation fails."""

from typing import Protocol

from brian.protocol.client import ClientError


class ErrorHandler[Response](Protocol):
    """
    An error handler is a role that decides what a caller receives when an
    operation fails.

    ``Response`` is the type the caller receives.
    """

    def handle(self, error: ClientError) -> Response:
        """
        Decide what the caller receives for a failure.

        :param error: Error a client raised while the operation ran.
        :return: What the caller receives instead of a result.
        """
        ...
