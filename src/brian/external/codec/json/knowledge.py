from dataclasses import dataclass

from brian.model.knowledge import Knowledge
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonKnowledgeCodec(Codec[Knowledge]):
    name = "knowledge"
    encoding = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "statement": {"type": "string", "description": "what is known, in one plain sentence"},
            "basis": {
                "type": "array",
                "items": {"type": "string"},
                "description": "ids of the information and knowledge it was derived from",
            },
            "reasoning": {"type": "string", "description": "why it was derived"},
            "reasoner": {"type": "string"},
            "supersedes": {
                "type": "array",
                "items": {"type": "string"},
                "description": "ids of the information and knowledge it shows no longer hold",
            },
        },
        "required": ["id", "statement", "basis", "reasoning", "reasoner", "supersedes"],
    }

    def encode(self, record: Knowledge) -> dict:
        return {
            "id": record.id,
            "statement": record.statement,
            "basis": list(record.basis),
            "reasoning": record.reasoning,
            "reasoner": record.reasoner,
            "supersedes": list(record.supersedes),
        }

    def decode(self, encoded: dict) -> Knowledge:
        return Knowledge(
            id=encoded["id"],
            statement=encoded["statement"],
            basis=tuple(encoded["basis"]),
            reasoning=encoded["reasoning"],
            reasoner=encoded["reasoner"],
            supersedes=tuple(encoded.get("supersedes", [])),
        )
