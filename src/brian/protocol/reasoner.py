"""Protocol for establishing knowledge from information."""

from typing import Protocol

from brian.model.information import Information
from brian.model.knowledge import Knowledge


class Reasoner[Interpretation, Content](Protocol):
    """Establish knowledge from information.

    ``Interpretation`` is what the information understood; ``Content`` is
    what is established from it. Any implementation (rules, a model, a
    person) may be plugged in.
    """

    @property
    def name(self) -> str:
        """
        Identify the reasoner, so what it established can be traced back to it.

        :return: The reasoner's name.
        """
        ...

    def reason(self, information: Information[Interpretation]) -> tuple[Knowledge[Content], ...]:
        """
        Establish knowledge from information.

        :param information: Information to reason from.
        :return: The knowledge established, each based on the information.
        """
        ...
