from dataclasses import dataclass

from protocol.receiver import Receiver
from protocol.rememberer import Rememberer


@dataclass(frozen=True)
class TextReceiver(Receiver[str]):
    rememberer: Rememberer[str]

    def receive(self, *data):
        for info in data:
            self.rememberer.remember(info)
