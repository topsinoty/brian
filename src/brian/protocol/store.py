"""Protocol for keeping records."""

from typing import Protocol

from brian.protocol.record import Record


class Store[Item: Record](Protocol):
    """Keep records and return them in a chosen form.

    ``Item`` is the type of record kept. The store does not interpret
    records; it only keeps the latest record for each id.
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
