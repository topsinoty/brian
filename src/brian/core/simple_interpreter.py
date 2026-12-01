from dataclasses import dataclass

from brian.protocol.interpreter import Interpreter


@dataclass(frozen=True)
class SimpleInterpreter[Information](Interpreter[Information, Information]):
    def interpret(self, data: Information) -> Information:
        return data
