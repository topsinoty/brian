import json
from dataclasses import dataclass

from brian.model.request import Request
from brian.protocol.client import Client


@dataclass(frozen=True)
class JsonClient[Data](Client[Request[Data, dict], dict]):
    client: Client[str, str]

    def ask(self, request: Request[Data, dict]) -> dict:
        encoding = json.dumps(request.encoding)
        data = json.dumps(request.data)

        prompt = (
            f"{request.task}\n\n"
            "Reply with a JSON object only, with no code fences and no other text, "
            f"matching this JSON Schema:\n{encoding}\n\n"
            f"Data:\n{data}"
        )
        reply = self.client.ask(prompt)

        return json.loads(reply)
