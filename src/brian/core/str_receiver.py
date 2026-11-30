from dataclasses import dataclass

from protocol import reviewer
from protocol.receiver import Receiver
from protocol.rememberer import Rememberer
from protocol.reviewer import Reviewer


@dataclass(frozen=True)
class StringReceiver[Information](Receiver[str]):
    rememberer: Rememberer[str]
    reviewer: Reviewer[str, Information]

    def receive(self, *data):
        for d in data:
            if self.reviewer.validate(d):
                # FIXME
                # there should be a processing here, and then it shouldn't just store the string...
                # a string is so unstructured and doesn't really give us much useful information or
                # relationship. the entities and other things could come in here... they would work here properly
                # currently the Information is still [data....unprocessed]
                self.rememberer.remember(d)
