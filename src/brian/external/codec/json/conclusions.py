from dataclasses import dataclass

from brian.model.conclusion import Conclusion
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonConclusionsCodec(Codec[tuple[Conclusion, ...]]):
    name = "conclusions"
    encoding = {
        "type": "object",
        "properties": {
            "conclusions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "statement": {"type": "string", "description": "what is concluded, in one plain sentence"},
                        "basis": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "ids of the information and knowledge it rests on",
                        },
                        "reasoning": {"type": "string", "description": "why it is concluded"},
                        "supersedes": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "ids of the given information and knowledge it shows no longer hold; "
                                           "empty if none",
                        },
                    },
                    "required": ["statement", "basis", "reasoning", "supersedes"],
                },
                "description": "what is concluded; empty if nothing is",
            },
        },
        "required": ["conclusions"],
    }

    def encode(self, record: tuple[Conclusion, ...]) -> dict:
        conclusions = []

        for conclusion in record:
            conclusions.append({
                "statement": conclusion.statement,
                "basis": list(conclusion.basis),
                "reasoning": conclusion.reasoning,
                "supersedes": list(conclusion.supersedes),
            })

        return {"conclusions": conclusions}

    def decode(self, encoded: dict) -> tuple[Conclusion, ...]:
        conclusions = []

        for conclusion in encoded["conclusions"]:
            conclusions.append(
                Conclusion(
                    statement=conclusion["statement"],
                    basis=tuple(conclusion["basis"]),
                    reasoning=conclusion["reasoning"],
                    supersedes=tuple(conclusion["supersedes"]),
                )
            )

        return tuple(conclusions)
