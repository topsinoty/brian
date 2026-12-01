from dataclasses import dataclass

from brian.model.cue import Cue
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonCuesCodec(Codec[tuple[Cue, ...]]):
    name = "cues"
    encoding = {
        "type": "object",
        "properties": {
            "cues": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string", "description": "a known entity name the request is about"},
                        "words": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "the words of the request that refer to it",
                        },
                    },
                    "required": ["name", "words"],
                },
                "description": "the known entities the request is about; empty if none",
            },
        },
        "required": ["cues"],
    }

    def encode(self, record: tuple[Cue, ...]) -> dict:
        cues = []

        for cue in record:
            cues.append({
                "name": cue.name,
                "words": list(cue.words),
            })

        return {"cues": cues}

    def decode(self, encoded: dict) -> tuple[Cue, ...]:
        cues = []

        for cue in encoded["cues"]:
            cues.append(
                Cue(
                    name=cue["name"],
                    words=tuple(cue["words"]),
                )
            )

        return tuple(cues)
