"""A relationship is a link of a given kind from one entity to another."""

from pydantic import Field

from brian.model.derived_record import DerivedRecord


class Relationship(DerivedRecord):
    """
    A relationship is a link of a given kind from one entity to another.

    ``subject`` and ``target`` are entity ids. ``holds`` is when the link
    holds. ``basis`` lists the information and knowledge it was related
    from.
    """

    subject: str = Field(description="id of the entity the relationship is from")
    kind: str = Field(description="a few words that name the link, without the target")
    target: str = Field(description="id of the entity the relationship is to")
    holds: str = Field(description="the time or condition under which the relationship holds, or \"unspecified\"")
    basis: tuple[str, ...] = Field(description="ids of the information and knowledge it was taken from")
