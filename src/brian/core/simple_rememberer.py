from dataclasses import dataclass

from protocol.rememberer import Rememberer
from protocol.store import Store


@dataclass(frozen=True)
class SimpleRememberer[Information](Rememberer[Information]):
    store: Store[Information]

    def remember(self, information: Information) -> None:
        self.store.store(information)
