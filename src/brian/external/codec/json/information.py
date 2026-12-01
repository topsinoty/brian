from dataclasses import dataclass

from brian.external.codec.json.meaning import JsonMeaningCodec
from brian.model.information import Information
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonInformationCodec(Codec[Information]):
    name = "information"
    meaning_codec = JsonMeaningCodec()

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
                "interpretation": self.meaning_codec.encoding,
                "interpreter": {"type": "string"},
            },
            "required": ["id", "basis", "interpretation", "interpreter"],
        }

    def encode(self, record: Information) -> dict:
        return {
            "id": record.id,
            "basis": list(record.basis),
            "interpretation": self.meaning_codec.encode(record.interpretation),
            "interpreter": record.interpreter,
        }

    def decode(self, encoded: dict) -> Information:
        return Information(
            id=encoded["id"],
            basis=tuple(encoded["basis"]),
            interpretation=self.meaning_codec.decode(encoded["interpretation"]),
            interpreter=encoded["interpreter"],
        )
