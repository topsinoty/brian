"""Something information and knowledge are about."""

from pydantic import Field

from brian.model.derived_record import DerivedRecord


class Entity(DerivedRecord):
    """A thing that information and knowledge are about.

    ``basis`` are the ids of the information and knowledge that mention
    it. Each new mention is appended, so the entity collects what is known
    about it. ``cues`` are words that bring it to mind besides its name;
    they are added when it is related and when it is recalled by meaning,
    so it is found more directly over time.
    """

    name: str = Field(description="what the entity is called")
    basis: tuple[str, ...] = Field(description="ids of the information and knowledge that mention it")
    cues: tuple[str, ...] = Field(description="words that bring it to mind besides its name")
