from dataclasses import dataclass

from brian.model.lookup import Lookup
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonLookupCodec(Codec[Lookup]):
    name = "lookup"
    encoding = {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "the request"},
            "names": {
                "type": "array",
                "items": {"type": "string"},
                "description": "names of the entities known",
            },
        },
        "required": ["query", "names"],
    }

    def encode(self, record: Lookup) -> dict:
        return {
            "query": record.query,
            "names": list(record.names),
        }

    def decode(self, encoded: dict) -> Lookup:
        return Lookup(
            query=encoded["query"],
            names=tuple(encoded["names"]),
        )
