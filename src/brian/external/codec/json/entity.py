from dataclasses import dataclass

from brian.model.entity import Entity
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonEntityCodec(Codec[Entity, dict]):
    name = "entity"
    encoding = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "name": {"type": "string", "description": "what the entity is called"},
            "knowledge": {
                "type": "array",
                "items": {"type": "string"},
                "description": "ids of the knowledge about it",
            },
        },
        "required": ["id", "name", "knowledge"],
    }

    def encode(self, record: Entity) -> dict:
        return {
            "id": record.id,
            "name": record.name,
            "knowledge": list(record.knowledge),
        }

    def decode(self, encoded: dict) -> Entity:
        return Entity(
            id=encoded["id"],
            name=encoded["name"],
            knowledge=tuple(encoded["knowledge"]),
        )
