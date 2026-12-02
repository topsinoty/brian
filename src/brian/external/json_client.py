import json
from dataclasses import dataclass

from pydantic import ValidationError

from brian.model.prompt import Prompt
from brian.model.request import Request
from brian.protocol.client import Client, ClientError
from brian.protocol.codec import Codec


def compact(value: dict) -> str:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False)


@dataclass(frozen=True)
class JsonClient[Data, Answer](Client[Request[Data], Answer]):
    client: Client[Prompt, str]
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
            f"{request.task}\n\n"
            "Answer with exactly one JSON object that matches the answer schema. "
            "No code fences, and no text before or after the object.\n"
            f"Answer schema: {answer_encoding}\n"
            f"Data schema (it describes how the data is packaged and is not part of the data): {data_encoding}\n"
            f"Data: {data}"
        )
        reply = self.client.ask(Prompt(text=prompt, answer_schema=self.answer_codec.encoding))

        try:
            return self.answer_codec.decode(json.loads(reply))
        except (json.JSONDecodeError, ValidationError, KeyError) as error:
            raise ClientError(f"{self.name} answered without what was asked: {error}") from error
