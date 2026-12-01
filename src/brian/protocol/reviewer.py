"""A reviewer is a role that gives verdicts on whether data is interpreted and whether information is relayed."""

from typing import Protocol

from brian.model.information import Information


class Reviewer[Data](Protocol):
    """
    A reviewer is a role that gives verdicts on whether data is
    interpreted and whether information is relayed.

    ``Data`` is the type of data checked.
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
