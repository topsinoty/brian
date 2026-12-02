from dataclasses import dataclass

from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonTextCodec(Codec[str]):
    @property
    def name(self) -> str:
        return "text"

    @property
    def encoding(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "the text as it was encountered"
                },
            },
            "required": ["text"],
        }

    def encode(self, record: str) -> dict:
        return {"text": record}

    def decode(self, encoded: dict) -> str:
        return encoded["text"]
