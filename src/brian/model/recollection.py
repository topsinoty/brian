"""What Brian recalls for a request."""

from pydantic import BaseModel, ConfigDict

from brian.model.entity import Entity
from brian.model.information import Information
from brian.model.knowledge import Knowledge
from brian.model.relationship import Relationship


class Recollection(BaseModel):
    """What is relevant to a request, reached through relating.

    ``entities`` are the entities the request names and those directly
    related to them; ``relationships`` connect them. ``information`` and
    ``knowledge`` are what those entities and relationships rest on, each
    with its own basis. ``outdated`` are the ids of the recalled records
    that no longer hold: superseded information and knowledge, and
    relationships that rest only on them.
    """

    model_config = ConfigDict(frozen=True)

    entities: tuple[Entity, ...]
    relationships: tuple[Relationship, ...]
    information: tuple[Information, ...]
    knowledge: tuple[Knowledge, ...]
    outdated: tuple[str, ...]
