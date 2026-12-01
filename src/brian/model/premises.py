"""What a reasoner reasons from."""

from pydantic import BaseModel, ConfigDict, Field

from brian.model.information import Information
from brian.model.knowledge import Knowledge


class Premises(BaseModel):
    """New information and what relating connected it to.

    ``related_information`` and ``related_knowledge`` are what is already
    known about the entities the new information mentions.
    """

    model_config = ConfigDict(frozen=True)

    information: Information
    related_information: tuple[Information, ...] = Field(
        description="information already known about the entities the new information mentions"
    )
    related_knowledge: tuple[Knowledge, ...] = Field(
        description="knowledge already known about the entities the new information mentions"
    )
