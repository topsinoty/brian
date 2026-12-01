from dataclasses import dataclass

from brian.model.experience import Experience
from brian.model.information import Information
from brian.protocol.rememberer import Rememberer
from brian.protocol.store import Store


@dataclass(frozen=True)
class SimpleRememberer(Rememberer):
    store: Store

    def remember_experience(self, experience: Experience) -> None:
        self.store.store_experience(experience)

    def remember_information(self, information: Information) -> None:
        self.store.store_information(information)
