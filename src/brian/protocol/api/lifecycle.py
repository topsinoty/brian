"""Protocol for starting and stopping."""

from typing import Protocol


class Lifecycle(Protocol):
    """Start before use and stop when done."""

    def start(self) -> None:
        """
        Prepare for use.

        :return: None.
        """
        ...

    def stop(self) -> None:
        """
        Finish outstanding work, then stop.

        :return: None.
        """
        ...
