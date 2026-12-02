"""A client is a role played by a model, a tool, a store, or a person outside the core that answers Brian's requests."""

from typing import Protocol


class Client[Request, Response](Protocol):
    """
    A client is a role played by a model, a tool, a store, or a person
    outside the core that answers Brian's requests.

    ``Request`` is the type of request it is sent; ``Response`` is the type
    of answer it returns.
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


class ClientError(Exception):
    """A client error is a failure of a client to answer a request."""
