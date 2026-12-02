"""An authenticator is a role that decides whether a caller may use Brian."""

from typing import Protocol


class Authenticator[Credential](Protocol):
    """
    An authenticator is a role that decides whether a caller may use Brian.

    ``Credential`` is the type of proof a caller presents.
    """

    def authenticate(self, credential: Credential) -> bool:
        """
        Decide whether the caller may use Brian.

        :param credential: Proof the caller presents.
        :return: True if the caller may use Brian, otherwise False.
        """
        ...
