from dataclasses import dataclass

from brian.external.description import describe
from brian.model.recollection import Recollection
from brian.protocol.relayer import Relayer


@dataclass(frozen=True)
class ConsoleRelayer(Relayer):
    def relay(self, recollection: Recollection) -> None:
        for line in describe(recollection):
            print(line)
