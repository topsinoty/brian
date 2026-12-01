"""Protocol for what Brian keeps."""

from typing import Protocol, Self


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


class Derived(Record, Protocol):
    """A record derived from other records.

    ``basis`` are the ids of the records it was derived from, so it can be
    traced to what it came from.
    """

    @property
    def basis(self) -> tuple[str, ...]:
        """
        Trace the record to what it was derived from.

        :return: The ids of the records it was derived from.
        """
        ...

    def _replace(self, *, basis: tuple[str, ...]) -> Self:
        """
        Copy the record with another basis.

        :param basis: The ids of the records it was derived from.
        :return: The copied record.
        """
        ...
