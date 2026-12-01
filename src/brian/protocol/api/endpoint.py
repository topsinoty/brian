"""An endpoint is an operation an API offers to its callers."""

from typing import Protocol


class Endpoint[Request, Response](Protocol):
    """
    An endpoint is an operation an API offers to its callers.

    ``Request`` is the type the caller sends; ``Response`` is the type
    returned to the caller.
    """

    @property
    def name(self) -> str:
        """
        Name the operation, so callers can ask for it.

        :return: The operation's name.
        """
        ...

    @property
    def description(self) -> str:
        """
        Describe the operation, so callers know when to use it.

        :return: The operation's description.
        """
        ...

    def handle(self, request: Request, /) -> Response:
        """
        Handle a request.

        :param request: Request sent by the caller.
        :return: The response to the caller.
        """
        ...
