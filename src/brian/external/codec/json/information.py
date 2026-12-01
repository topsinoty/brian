from dataclasses import dataclass

from brian.model.information import Information
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonInformationCodec[Interpretation](Codec[Information[Interpretation], dict]):
    interpretation_codec: Codec[Interpretation, dict]
    name = "information"

    @property
    def encoding(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "id": {"type": "string"},
                "basis": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "ids of the experiences it was interpreted from",
                },
                "interpretation": self.interpretation_codec.encoding,
                "interpreter": {"type": "string"},
            },
            "required": ["id", "basis", "interpretation", "interpreter"],
        }

    def encode(self, record: Information[Interpretation]) -> dict:
        return {
            "id": record.id,
            "basis": list(record.basis),
            "interpretation": self.interpretation_codec.encode(record.interpretation),
            "interpreter": record.interpreter,
        }

    def decode(self, encoded: dict) -> Information[Interpretation]:
        return Information(
            id=encoded["id"],
            basis=tuple(encoded["basis"]),
            interpretation=self.interpretation_codec.decode(encoded["interpretation"]),
            interpreter=encoded["interpreter"],
        )
