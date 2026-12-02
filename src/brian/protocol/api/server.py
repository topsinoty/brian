"""A server is a role that runs an API: it takes calls until it is stopped, then shuts down."""

from typing import Protocol


class Server(Protocol):
    """A server is a role that runs an API: it takes calls until it is stopped, then shuts down."""

    def serve(self) -> None:
        """
        Take calls until stopped, then shut down.

        :return: None.
        """
        ...
