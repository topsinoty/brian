from dataclasses import dataclass

from brian.model.request import Request
from brian.protocol.client import Client
from brian.protocol.codec import Codec
from brian.protocol.interpreter import Interpreter


@dataclass(frozen=True)
class ClientInterpreter[Data, Interpretation, Encoded](Interpreter[Data, Interpretation]):
    client: Client[Request[Data, Encoded], Encoded]
    codec: Codec[Interpretation, Encoded]
    name: str = ''
    task: str = (
        "Interpret the data within the context it is read in. "
        "Do not add anything the data does not support."
    )

    def interpret(self, data: Data) -> Interpretation:
        request = Request(task=self.task, encoding=self.codec.encoding, data=data)
        reply = self.client.ask(request)
        return self.codec.decode(reply)
