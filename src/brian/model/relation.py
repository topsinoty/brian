"""A relation is a relationship as a relater states it, naming its entities instead of identifying them."""

from pydantic import BaseModel, ConfigDict, Field


class Relation(BaseModel):
    """
    A relation is a relationship as a relater states it, naming its
    entities instead of identifying them.

    ``subject`` and ``target`` are entity names. ``holds`` is when it
    holds. ``subject_cues`` and ``target_cues`` are aliases, pronouns, and
    attributes that bring each entity to mind.
    """

    model_config = ConfigDict(frozen=True)

    subject: str = Field(description="name of the entity the relationship is from")
    kind: str = Field(description="a few words that name the link, without the target")
    target: str = Field(description="name of the entity the relationship is to")
    holds: str = Field(description="the time or condition under which the relationship holds, or \"unspecified\"")
    subject_cues: tuple[str, ...] = Field(
        description="other words that bring the subject to mind: aliases, pronouns, attributes"
    )
    target_cues: tuple[str, ...] = Field(
        description="other words that bring the target to mind: aliases, pronouns, attributes"
    )
