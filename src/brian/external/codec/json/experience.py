from dataclasses import dataclass

from brian.model.experience import Experience
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonExperienceCodec(Codec[Experience, dict]):
    name = "experience"
    encoding = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "data": {"description": "what was encountered"},
            "source": {"type": "string", "description": "where it came from"},
            "encountered_at": {"type": "string", "description": "when it was encountered"},
        },
        "required": ["id", "data", "source", "encountered_at"],
    }

    def encode(self, record: Experience) -> dict:
        return {
            "id": record.id,
            "data": record.data,
            "source": record.source,
            "encountered_at": record.encountered_at,
        }

    def decode(self, encoded: dict) -> Experience:
        return Experience(
            id=encoded["id"],
            data=encoded["data"],
            source=encoded["source"],
            encountered_at=encoded["encountered_at"],
        )
