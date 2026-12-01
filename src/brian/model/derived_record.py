"""A derived record is a record that is derived from other records."""

from typing import Self

from pydantic import BaseModel, ConfigDict, Field


class DerivedRecord(BaseModel):
    """
    A derived record is a record that is derived from other records.

    ``basis`` lists the ids of those records, so it can be traced back to
    them.
    """

    model_config = ConfigDict(frozen=True)

    id: str
    basis: tuple[str, ...] = Field(description="ids of the records it was derived from")

    def rebased(self, basis: tuple[str, ...]) -> Self:
        """
        Copy the record with a different basis.

        :param basis: The ids of the records it was derived from.
        :return: The copied record.
        """
        return self.model_copy(update={"basis": basis})
