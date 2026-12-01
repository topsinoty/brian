from dataclasses import dataclass

from brian.model.relation import Relation
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonRelationsCodec(Codec[tuple[Relation, ...]]):
    name = "relations"
    encoding = {
        "type": "object",
        "properties": {
            "relations": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "subject": {"type": "string", "description": "name of the entity the relationship is from"},
                        "kind": {"type": "string", "description": "the relationship, in a few words"},
                        "target": {"type": "string", "description": "name of the entity the relationship is to"},
                        "holds": {"type": "string", "description": "when the relationship holds, or \"unspecified\""},
                    },
                    "required": ["subject", "kind", "target", "holds"],
                },
                "description": "the relationships stated; empty if none are",
            },
        },
        "required": ["relations"],
    }

    def encode(self, record: tuple[Relation, ...]) -> dict:
        relations = []

        for relation in record:
            relations.append({
                "subject": relation.subject,
                "kind": relation.kind,
                "target": relation.target,
                "holds": relation.holds,
            })

        return {"relations": relations}

    def decode(self, encoded: dict) -> tuple[Relation, ...]:
        relations = []

        for relation in encoded["relations"]:
            relations.append(
                Relation(
                    subject=relation["subject"],
                    kind=relation["kind"],
                    target=relation["target"],
                    holds=relation["holds"],
                )
            )

        return tuple(relations)
