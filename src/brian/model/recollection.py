"""A recollection is the part of memory that is relevant to a question."""

from pydantic import BaseModel, ConfigDict

from brian.model.entity import Entity
from brian.model.information import Information
from brian.model.knowledge import Knowledge
from brian.model.relationship import Relationship


class Recollection(BaseModel):
    """
    A recollection is the part of memory that is relevant to a question.

    ``entities`` are the entities the question names and the entities
    directly related to them. ``relationships`` link them. ``information``
    and ``knowledge`` are what those rest on. ``outdated`` lists the found
    information and knowledge that later knowledge shows no longer hold.
    ``unsupported`` lists the found relationships whose whole basis is
    outdated; losing support does not make them wrong, so they need
    reconsidering.
    """

    model_config = ConfigDict(frozen=True)

    entities: tuple[Entity, ...]
    relationships: tuple[Relationship, ...]
    information: tuple[Information, ...]
    knowledge: tuple[Knowledge, ...]
    outdated: tuple[str, ...]
    unsupported: tuple[str, ...]
