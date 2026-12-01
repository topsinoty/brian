from dataclasses import dataclass

from brian.protocol.relayer import Relayer

@dataclass(frozen=True)
class ConsoleRelayer[Information](Relayer[Information]):
    def relay(self, information: Information) -> None:
        print(repr(information))
