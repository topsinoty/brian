"""Protocol for what Brian keeps."""

from typing import Protocol


class Record(Protocol):
    """Something Brian keeps, counted by its identity.

    Two records with the same ``id`` are the same record; the later one
    replaces the earlier.
    """

    @property
    def id(self) -> str:
        """
        Identify the record.

        :return: The record's id.
        """
        ...
