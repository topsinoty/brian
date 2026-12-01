"""Protocol for converting records to and from another form."""

from typing import Protocol


class Codec[Record, Encoded](Protocol):
    """Convert records into a form that can be kept, and back.

    ``Record`` is the record converted; ``Encoded`` is the form it is
    kept in.
    """

    @property
    def name(self) -> str:
        """
        Name the kind of record converted, so kept forms of different
        kinds can share one place.

        :return: The name of the kind of record.
        """
        ...

    @property
    def encoding(self) -> Encoded:
        """
        Describe the kept form, so others know what to provide.

        :return: A description of the kept form, in that form.
        """
        ...

    def encode(self, record: Record) -> Encoded:
        """
        Convert a record into its kept form.

        :param record: Record to convert.
        :return: The record in its kept form.
        """
        ...

    def decode(self, encoded: Encoded) -> Record:
        """
        Convert a kept form back into a record.

        :param encoded: Kept form to convert.
        :return: The record.
        """
        ...
