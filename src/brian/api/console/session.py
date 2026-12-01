from dataclasses import dataclass

from brian.protocol.client import Client
from brian.protocol.receiver import Receiver


@dataclass(frozen=True)
class ConsoleSession(Receiver[str]):
    remember: Client[str, str]
    recall: Client[str, str]

    def receive(self, *data: str) -> None:
        for line in data:
            if line.endswith("?"):
                print(self.recall.ask(line))
            else:
                print(self.remember.ask(line))
