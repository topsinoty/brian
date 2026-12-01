"""Protocol for validating incoming data and reviewing information."""

from typing import Protocol

from brian.model.information import Information


class Reviewer[Data](Protocol):
    """Check data before remembering and review information before relaying.

    ``Data`` is the input to validation.
    """

    def validate(self, data: Data) -> bool:
        """
        Decide whether data needs to be interpreted into new information.

        :param data: Data to check before interpreting.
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
