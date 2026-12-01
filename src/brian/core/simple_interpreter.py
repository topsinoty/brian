from dataclasses import dataclass

from brian.protocol.interpreter import Interpreter


@dataclass(frozen=True)
class SimpleInterpreter[Data](Interpreter[Data, Data]):
    name = "simple"

    def interpret(self, data: Data) -> Data:
        return data
