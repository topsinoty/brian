from dataclasses import dataclass

from pydantic import BaseModel

from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonModelCodec[Record: BaseModel](Codec[Record]):
    model: type[Record]
    kind: str

    @property
    def name(self) -> str:
        return self.kind

    @property
    def encoding(self) -> dict:
        return self.model.model_json_schema()

    def encode(self, record: Record) -> dict:
        return record.model_dump(mode="json")

    def decode(self, encoded: dict) -> Record:
        return self.model.model_validate(encoded)
