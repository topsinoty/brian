from dataclasses import dataclass

from brian.protocol.client import Client
from brian.protocol.interpreter import Interpreter


@dataclass(frozen=True)
class ClientInterpreter[Data, Interpretation](Interpreter[Data, Interpretation]):
    client: Client[Data, Interpretation]
    name: str = ''

    def interpret(self, data: Data) -> Interpretation:
        return self.client.ask(data)
