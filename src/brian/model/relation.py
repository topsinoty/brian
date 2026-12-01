"""How a relater says entities relate."""

from pydantic import BaseModel, ConfigDict, Field


class Relation(BaseModel):
    """A link of some kind from one entity to another, by name.

    ``subject`` and ``target`` are entity names. ``holds`` is when the
    link holds. ``subject_cues`` and ``target_cues`` are other words that
    bring each entity to mind: aliases, pronouns, and attributes.
    """

    model_config = ConfigDict(frozen=True)

    subject: str = Field(description="name of the entity the relationship is from")
    kind: str = Field(description="the relationship, in a few words")
    target: str = Field(description="name of the entity the relationship is to")
    holds: str = Field(description="when the relationship holds, or \"unspecified\"")
    subject_cues: tuple[str, ...] = Field(
        description="other words that bring the subject to mind: aliases, pronouns, attributes"
    )
    target_cues: tuple[str, ...] = Field(
        description="other words that bring the target to mind: aliases, pronouns, attributes"
    )
