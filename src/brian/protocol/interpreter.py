"""Protocol for interpreting data into information."""

from typing import Protocol


class Interpreter[Data, Information](Protocol):
    """Interpret data to produce information.

    ``Data`` is the encountered input; ``Information`` is that data
    interpreted within a context. Any implementation (rules, a model, a
    person) may be plugged in.
    """

    def interpret(self, data: Data) -> Information:
        """
        Interpret data into information.

        :param data: Data to interpret.
        :return: The interpreted information.
        """
        ...
