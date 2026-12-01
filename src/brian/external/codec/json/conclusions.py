from dataclasses import dataclass

from brian.model.conclusion import Conclusion
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonConclusionsCodec[Content](Codec[tuple[Conclusion[Content], ...], dict]):
    content_codec: Codec[Content, dict]
    name = "conclusions"

    @property
    def encoding(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "conclusions": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "content": self.content_codec.encoding,
                            "reasoning": {"type": "string", "description": "why it is concluded"},
                        },
                        "required": ["content", "reasoning"],
                    },
                    "description": "what is concluded; empty if nothing is",
                },
            },
            "required": ["conclusions"],
        }

    def encode(self, record: tuple[Conclusion[Content], ...]) -> dict:
        conclusions = []

        for conclusion in record:
            conclusions.append({
                "content": self.content_codec.encode(conclusion.content),
                "reasoning": conclusion.reasoning,
            })

        return {"conclusions": conclusions}

    def decode(self, encoded: dict) -> tuple[Conclusion[Content], ...]:
        conclusions = []

        for conclusion in encoded["conclusions"]:
            conclusions.append(
                Conclusion(
                    content=self.content_codec.decode(conclusion["content"]),
                    reasoning=conclusion["reasoning"],
                )
            )

        return tuple(conclusions)
