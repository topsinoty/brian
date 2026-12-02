"""Relations are the set of relations a relater states for one statement."""

from pydantic import BaseModel, ConfigDict, Field

from brian.model.relation import Relation


class Relations(BaseModel):
    """Relations are the set of relations a relater states for one statement."""

    model_config = ConfigDict(frozen=True)

    relations: tuple[Relation, ...] = Field(description="the relationships the statement states; empty if none")
