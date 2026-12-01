from dataclasses import dataclass

from brian.model.meaning import Meaning
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonMeaningCodec(Codec[Meaning]):
    name = "meaning"
    encoding = {
        "type": "object",
        "properties": {
            "statement": {"type": "string", "description": "what the data states, in one plain sentence"},
            "context": {"type": "string", "description": "the situation or purpose the data is read in, not its format or packaging"},
            "gaps": {
                "type": "array",
                "items": {"type": "string"},
                "description": "what is missing or ambiguous; empty if nothing is",
            },
        },
        "required": ["statement", "context", "gaps"],
    }

    def encode(self, record: Meaning) -> dict:
        return {
            "statement": record.statement,
            "context": record.context,
            "gaps": list(record.gaps),
        }

    def decode(self, encoded: dict) -> Meaning:
        return Meaning(
            statement=encoded["statement"],
            context=encoded["context"],
            gaps=tuple(encoded["gaps"]),
        )
