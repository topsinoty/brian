"""Protocol for interpreting data."""

from typing import Protocol


class Interpreter[Data, Interpretation](Protocol):
    """Interpret data to produce an interpretation of it.

    ``Data`` is the encountered input; ``Interpretation`` is what is
    understood from it. Any implementation (rules, a model, a person) may
    be plugged in.
    """

    @property
    def name(self) -> str:
        """
        Identify the interpreter, so what it produced can be traced back to it.

        :return: The interpreter's name.
        """
        ...

    def interpret(self, data: Data) -> Interpretation:
        """
        Interpret data.

        :param data: Data to interpret.
        :return: What is understood from the data.
        """
        ...
