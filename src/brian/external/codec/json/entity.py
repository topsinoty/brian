from dataclasses import dataclass

from brian.model.entity import Entity
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonEntityCodec(Codec[Entity]):
    name = "entity"
    encoding = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "name": {"type": "string", "description": "what the entity is called"},
            "basis": {
                "type": "array",
                "items": {"type": "string"},
                "description": "ids of the information and knowledge that mention it",
            },
            "cues": {
                "type": "array",
                "items": {"type": "string"},
                "description": "words that bring it to mind besides its name",
            },
        },
        "required": ["id", "name", "basis", "cues"],
    }

    def encode(self, record: Entity) -> dict:
        return {
            "id": record.id,
            "name": record.name,
            "basis": list(record.basis),
            "cues": list(record.cues),
        }

    def decode(self, encoded: dict) -> Entity:
        return Entity(
            id=encoded["id"],
            name=encoded["name"],
            basis=tuple(encoded["basis"]),
            cues=tuple(encoded.get("cues", [])),
        )
