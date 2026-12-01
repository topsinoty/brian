import json
from dataclasses import dataclass

from brian.model.request import Request
from brian.protocol.client import Client
from brian.protocol.codec import Codec


@dataclass(frozen=True)
class JsonClient[Data, Answer](Client[Request[Data], Answer]):
    client: Client[str, str]
    data_codec: Codec[Data]
    answer_codec: Codec[Answer]

    @property
    def name(self) -> str:
        return self.client.name

    def ask(self, request: Request[Data]) -> Answer:
        answer_encoding = json.dumps(self.answer_codec.encoding)
        data_encoding = json.dumps(self.data_codec.encoding)
        data = json.dumps(self.data_codec.encode(request.data))

        prompt = (
            f"{request.task}\n\n"
            "Reply with a JSON object only, with no code fences and no other text, "
            f"matching this JSON Schema:\n{answer_encoding}\n\n"
            "The data is packaged as JSON matching the JSON Schema below. "
            "The packaging is not part of the data.\n"
            f"{data_encoding}\n\n"
            f"Data:\n{data}"
        )
        reply = self.client.ask(prompt)

        return self.answer_codec.decode(json.loads(reply))
