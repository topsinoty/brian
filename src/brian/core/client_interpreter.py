from dataclasses import dataclass

from brian.protocol.client import Client
from brian.protocol.interpreter import Interpreter


@dataclass(frozen=True)
class ClientInterpreter[Data, Information](Interpreter[Data, Information]):
    client: Client[Data, Information]

    def interpret(self, data: Data) -> Information:
        return self.client.ask(data)
