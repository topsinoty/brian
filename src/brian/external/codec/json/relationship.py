from dataclasses import dataclass

from brian.model.relationship import Relationship
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonRelationshipCodec(Codec[Relationship, dict]):
    name = "relationship"
    encoding = {
        "type": "object",
        "properties": {
            "subject": {"type": "string", "description": "name of the entity the relationship is from"},
            "kind": {"type": "string", "description": "the relationship, in a few words"},
            "target": {"type": "string", "description": "name of the entity the relationship is to"},
            "holds": {"type": "string", "description": "when the relationship holds, or \"unspecified\""},
        },
        "required": ["subject", "kind", "target", "holds"],
    }

    def encode(self, record: Relationship) -> dict:
        return {
            "subject": record.subject,
            "kind": record.kind,
            "target": record.target,
            "holds": record.holds,
        }

    def decode(self, encoded: dict) -> Relationship:
        return Relationship(
            subject=encoded["subject"],
            kind=encoded["kind"],
            target=encoded["target"],
            holds=encoded["holds"],
        )
