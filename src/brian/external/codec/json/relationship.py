from dataclasses import dataclass

from brian.model.relationship import Relationship
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonRelationshipCodec(Codec[Relationship]):
    name = "relationship"
    encoding = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "subject": {"type": "string", "description": "id of the entity the relationship is from"},
            "kind": {"type": "string", "description": "the relationship, in a few words"},
            "target": {"type": "string", "description": "id of the entity the relationship is to"},
            "holds": {"type": "string", "description": "when the relationship holds, or \"unspecified\""},
            "basis": {
                "type": "array",
                "items": {"type": "string"},
                "description": "ids of the information and knowledge it was related from",
            },
        },
        "required": ["id", "subject", "kind", "target", "holds", "basis"],
    }

    def encode(self, record: Relationship) -> dict:
        return {
            "id": record.id,
            "subject": record.subject,
            "kind": record.kind,
            "target": record.target,
            "holds": record.holds,
            "basis": list(record.basis),
        }

    def decode(self, encoded: dict) -> Relationship:
        return Relationship(
            id=encoded["id"],
            subject=encoded["subject"],
            kind=encoded["kind"],
            target=encoded["target"],
            holds=encoded["holds"],
            basis=tuple(encoded["basis"]),
        )
