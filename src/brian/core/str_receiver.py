from dataclasses import dataclass

from protocol.interpreter import Interpreter
from protocol.receiver import Receiver
from protocol.rememberer import Rememberer
from protocol.reviewer import Reviewer


@dataclass(frozen=True)
class StringReceiver[Information](Receiver[str]):
    rememberer: Rememberer[Information]
    reviewer: Reviewer[str, Information]
    interpreter: Interpreter[str, Information]

    def receive(self, *data):
        for d in data:
            if self.reviewer.validate(d):
                self.rememberer.remember(self.interpreter.interpret(d))
