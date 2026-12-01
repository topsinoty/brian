from dataclasses import dataclass

from brian.model.information import Information
from brian.protocol.interpreter import Interpreter
from brian.protocol.receiver import Receiver
from brian.protocol.rememberer import Rememberer
from brian.protocol.reviewer import Reviewer


@dataclass(frozen=True)
class StringReceiver[Information](Receiver[str]):
    rememberer: Rememberer[Information]
    reviewer: Reviewer[str, Information]
    interpreter: Interpreter[str, Information]
class StringReceiver(Receiver[str]):
    rememberer: Rememberer
    reviewer: Reviewer[str]
    interpreter: Interpreter

    def receive(self, *data):
        for d in data:
            if self.reviewer.validate(d):
                self.rememberer.remember(self.interpreter.interpret(d))
