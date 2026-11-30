from dataclasses import dataclass, field

from protocol.storage import Store


@dataclass(frozen=True)
class MemoryStore[Information](Store[Information]):
    storage: list[Information] = field(default_factory=list)

    def store(self, information: Information) -> None:
        self.storage.append(information)

    def fetch(self) -> Information:
        return tuple(self.storage)
