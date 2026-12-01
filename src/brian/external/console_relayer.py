from dataclasses import dataclass

from brian.model.information import Information
from brian.protocol.relayer import Relayer

@dataclass(frozen=True)
class ConsoleRelayer(Relayer):
    def relay(self, information: Information) -> None:
        print(repr(information))
