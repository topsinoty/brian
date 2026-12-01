"""What a relater answers."""

from pydantic import BaseModel, ConfigDict, Field

from brian.model.relation import Relation


class Relations(BaseModel):
    """The relationships a statement states."""

    model_config = ConfigDict(frozen=True)

    relations: tuple[Relation, ...] = Field(description="the relationships stated; empty if none are")
