import json
from dataclasses import dataclass

from pydantic import ValidationError

from brian.model.request import Request
from brian.protocol.client import Client, ClientError
from brian.protocol.codec import Codec


def compact(value: dict) -> str:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False)


@dataclass(frozen=True)
class JsonClient[Data, Answer](Client[Request[Data], Answer]):
    client: Client[str, str]
    data_codec: Codec[Data]
    answer_codec: Codec[Answer]

    @property
    def name(self) -> str:
        return self.client.name

    def ask(self, request: Request[Data]) -> Answer:
        answer_encoding = compact(self.answer_codec.encoding)
        data_encoding = compact(self.data_codec.encoding)
        data = compact(self.data_codec.encode(request.data))

        prompt = (
            f"{request.task}\n"
            "Reply with only a JSON object matching the answer schema, with no code fences.\n"
            f"Answer schema: {answer_encoding}\n"
            f"Data schema, which is packaging and not part of the data: {data_encoding}\n"
            f"Data: {data}"
        )
        reply = self.client.ask(prompt)

        try:
            return self.answer_codec.decode(json.loads(reply))
        except (json.JSONDecodeError, ValidationError, KeyError) as error:
            raise ClientError(f"{self.name} answered without what was asked: {error}") from error
