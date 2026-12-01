import json
from dataclasses import dataclass
from pathlib import Path

from brian.protocol.store import Store


@dataclass(frozen=True)
class FileStore[Information](Store[Information]):
    path: Path

    def store(self, information: Information) -> None:
        with self.path.open("a") as file:
            file.write(json.dumps(information) + "\n")

    def fetch(self) -> tuple[Information, ...]:
        if not self.path.exists():
            return ()
        with self.path.open() as file:
            return tuple(json.loads(line) for line in file)
