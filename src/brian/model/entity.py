"""An entity is a particular that information and knowledge are about."""

from pydantic import Field

from brian.model.derived_record import DerivedRecord


class Entity(DerivedRecord):
    """
    An entity is a particular that information and knowledge are about: a
    person, place, thing, event, or idea.

    ``basis`` lists the information and knowledge that mention it.
    ``cues`` are words other than its name that bring it to mind: aliases,
    pronouns, and attributes. Brian adds cues over time.
    """

    name: str = Field(description="the name the entity is called by")
    basis: tuple[str, ...] = Field(description="ids of the information and knowledge that mention it")
    cues: tuple[str, ...] = Field(
        description="words other than its name that bring it to mind: aliases, pronouns, attributes"
    )
