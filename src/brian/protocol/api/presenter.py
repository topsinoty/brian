"""A presenter is a role that turns a result into the form a caller receives."""

from typing import Protocol


class Presenter[Item, Form](Protocol):
    """
    A presenter is a role that turns a result into the form a caller receives.

    ``Item`` is the type of result; ``Form`` is the type the caller receives.
    """

    def present(self, item: Item) -> Form:
        """
        Turn a result into the form the caller receives.

        :param item: Result to present.
        :return: The result in the caller's form.
        """
        ...
