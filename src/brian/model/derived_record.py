"""What every record derived from other records has in common."""

from typing import Self

from pydantic import BaseModel, ConfigDict, Field


class DerivedRecord(BaseModel):
    """A record that can be traced to what it was derived from.

    ``basis`` are the ids of the records it was derived from.
    """

    model_config = ConfigDict(frozen=True)

    id: str
    basis: tuple[str, ...] = Field(description="ids of the records it was derived from")

    def rebased(self, basis: tuple[str, ...]) -> Self:
        """
        Copy the record with another basis.

        :param basis: The ids of the records it was derived from.
        :return: The copied record.
        """
        return self.model_copy(update={"basis": basis})
