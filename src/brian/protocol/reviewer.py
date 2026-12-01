"""Protocol for validating incoming data and reviewing information."""

from typing import Protocol


class Reviewer[Data, Information](Protocol):
    """Check data before remembering and review information before relaying.

    ``Data`` is the input to validation; ``Information`` is the content
    examined before it is relayed. They may be different types.
    """

    def validate(self, data: Data) -> bool:
        """
        Decide whether data may proceed to be remembered.

        :param data: Data to check before remembering.
        :return: True if it passes validation, otherwise False.
        """
        ...

    def review(self, information: Information) -> bool:
        """
        Decide whether information may proceed to be relayed.

        :param information: Information to review.
        :return: True if it passes review, otherwise False.
        """
        ...
