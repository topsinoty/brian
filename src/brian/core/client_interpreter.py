from dataclasses import dataclass

from protocol.client import Client
from protocol.interpreter import Interpreter

INSTRUCTION = (
    "Interpret the data below. State the entities, their relationships, when they hold, "
    "and how certain they are. Do not add anything the data does not support. "
    "Reply with the interpretation only.\n\n"
)


@dataclass(frozen=True)
class ClientInterpreter[Information](Interpreter[str, Information]):
    client: Client[str, Information]

    def interpret(self, data: str) -> Information:
        return self.client.ask(INSTRUCTION + data)
