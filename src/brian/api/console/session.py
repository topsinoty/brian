from dataclasses import dataclass

from brian.protocol.brian import Brian
from brian.protocol.receiver import Receiver
from brian.protocol.relayer import Relayer


@dataclass(frozen=True)
class ConsoleSession(Receiver[str]):
    brian: Brian[str, str]
    relayer: Relayer

    def receive(self, *data: str) -> None:
        for line in data:
            if line.endswith("?"):
                self.relayer.relay(self.brian.retrieve(line))
            else:
                self.brian.receive(line)
                print(f"remembered: {line}")
