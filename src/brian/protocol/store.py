"""A store is a role that keeps records and returns the latest record for each id."""

from typing import Protocol

from brian.protocol.record import Record


class Store[Item: Record](Protocol):
    """
    A store is a role that keeps records and returns the latest record for
    each id.

    ``Item`` is the type of record kept. A store does not interpret
    records.
    """

    def save(self, record: Item) -> None:
        """
        Keep a record, replacing any record kept with the same id.

        :param record: Record to keep.
        :return: None.
        """
        ...

    def fetch(self) -> dict[str, Item]:
        """
        Return the records available from the store.

        :return: The latest record for each id.
        """
        ...
