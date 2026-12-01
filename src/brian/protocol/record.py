"""A record is an item Brian keeps, identified by its id."""

from typing import Protocol, Self


class Record(Protocol):
    """
    A record is an item Brian keeps, identified by its id.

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
    """
    A derived record is a record that is derived from other records.

    ``basis`` lists the ids of those records, so it can be traced back to
    them.
    """

    @property
    def basis(self) -> tuple[str, ...]:
        """
        Trace the record to what it was derived from.

        :return: The ids of the records it was derived from.
        """
        ...

    def rebased(self, basis: tuple[str, ...]) -> Self:
        """
        Copy the record with another basis.

        :param basis: The ids of the records it was derived from.
        :return: The copied record.
        """
        ...
