"""A codec is a converter between a record and the plain dict it is kept as."""

from typing import Protocol


class Codec[Record](Protocol):
    """
    A codec is a converter between a record and the plain dict it is kept
    as.

    ``Record`` is the type of record converted.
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
    def encoding(self) -> dict:
        """
        Describe the kept form, so others know what to provide.

        :return: A description of the kept form.
        """
        ...

    def encode(self, record: Record) -> dict:
        """
        Convert a record into its kept form.

        :param record: Record to convert.
        :return: The record in its kept form.
        """
        ...

    def decode(self, encoded: dict) -> Record:
        """
        Convert a kept form back into a record.

        :param encoded: Kept form to convert.
        :return: The record.
        """
        ...
