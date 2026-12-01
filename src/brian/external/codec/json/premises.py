from dataclasses import dataclass

from brian.external.codec.json.information import JsonInformationCodec
from brian.external.codec.json.knowledge import JsonKnowledgeCodec
from brian.model.premises import Premises
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonPremisesCodec(Codec[Premises]):
    name = "premises"
    information_codec = JsonInformationCodec()
    knowledge_codec = JsonKnowledgeCodec()

    @property
    def encoding(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "information": self.information_codec.encoding,
                "related_information": {
                    "type": "array",
                    "items": self.information_codec.encoding,
                    "description": "information already known about the entities the new information mentions",
                },
                "related_knowledge": {
                    "type": "array",
                    "items": self.knowledge_codec.encoding,
                    "description": "knowledge already known about the entities the new information mentions",
                },
            },
            "required": ["information", "related_information", "related_knowledge"],
        }

    def encode(self, record: Premises) -> dict:
        related_information = [self.information_codec.encode(each) for each in record.related_information]
        related_knowledge = [self.knowledge_codec.encode(each) for each in record.related_knowledge]

        return {
            "information": self.information_codec.encode(record.information),
            "related_information": related_information,
            "related_knowledge": related_knowledge,
        }

    def decode(self, encoded: dict) -> Premises:
        related_information = [self.information_codec.decode(each) for each in encoded["related_information"]]
        related_knowledge = [self.knowledge_codec.decode(each) for each in encoded["related_knowledge"]]

        return Premises(
            information=self.information_codec.decode(encoded["information"]),
            related_information=tuple(related_information),
            related_knowledge=tuple(related_knowledge),
        )
