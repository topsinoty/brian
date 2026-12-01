"""Protocol for consulting an external client."""

from typing import Protocol


class Client[Request, Response](Protocol):
    """Send a request to an external client and return its response.

    ``Request`` is the type sent to the client; ``Response`` is the type
    it returns. The client may be a model, a tool, or a person.
    """

    @property
    def name(self) -> str:
        """
        Identify the client, so what it answered can be traced back to it.

        :return: The client's name.
        """
        ...

    def ask(self, request: Request) -> Response:
        """
        Ask the client and wait for its response.

        :param request: Request to send.
        :return: The client's response.
        """
        ...
