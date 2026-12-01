from dataclasses import dataclass

from brian.model.information import Information
from brian.protocol.rememberer import Rememberer
from brian.protocol.store import Store


@dataclass(frozen=True)
class SimpleRememberer(Rememberer):
    store: Store

    def remember(self, information: Information) -> None:
        self.store.store(information)
