"""Premises are the information and knowledge a reasoner reasons from."""

from pydantic import BaseModel, ConfigDict, Field

from brian.model.information import Information
from brian.model.knowledge import Knowledge


class Premises(BaseModel):
    """
    Premises are the information and knowledge a reasoner reasons from.

    ``information`` is the new information. ``related_information`` and
    ``related_knowledge`` are what Brian already has about the entities it
    mentions.
    """

    model_config = ConfigDict(frozen=True)

    information: Information
    related_information: tuple[Information, ...] = Field(
        description="information Brian already has about what the new information mentions"
    )
    related_knowledge: tuple[Knowledge, ...] = Field(
        description="knowledge Brian already established about what the new information mentions"
    )
