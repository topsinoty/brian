from dataclasses import dataclass

from brian.model.recollection import Recollection
from brian.protocol.api.presenter import Presenter
from brian.protocol.relayer import Relayer


@dataclass(frozen=True)
class ConsoleRelayer(Relayer):
    presenter: Presenter[Recollection, str]

    def relay(self, recollection: Recollection) -> None:
        print(self.presenter.present(recollection))
