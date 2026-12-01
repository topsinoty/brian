from dataclasses import dataclass

from brian.model.knowledge import Knowledge
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonKnowledgeCodec[Content](Codec[Knowledge[Content], dict]):
    content_codec: Codec[Content, dict]
    name = "knowledge"

    @property
    def encoding(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "id": {"type": "string"},
                "content": self.content_codec.encoding,
                "basis": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "ids of the information it was established from",
                },
                "reasoning": {"type": "string", "description": "why it was established"},
                "reasoner": {"type": "string"},
            },
            "required": ["id", "content", "basis", "reasoning", "reasoner"],
        }

    def encode(self, record: Knowledge[Content]) -> dict:
        return {
            "id": record.id,
            "content": self.content_codec.encode(record.content),
            "basis": list(record.basis),
            "reasoning": record.reasoning,
            "reasoner": record.reasoner,
        }

    def decode(self, encoded: dict) -> Knowledge[Content]:
        return Knowledge(
            id=encoded["id"],
            content=self.content_codec.decode(encoded["content"]),
            basis=tuple(encoded["basis"]),
            reasoning=encoded["reasoning"],
            reasoner=encoded["reasoner"],
        )
