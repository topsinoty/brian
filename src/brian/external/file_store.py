import json
from dataclasses import dataclass
from pathlib import Path

from brian.protocol.codec import Codec
from brian.protocol.record import Record
from brian.protocol.store import Store


@dataclass(frozen=True)
class FileStore[Item: Record](Store[Item]):
    path: Path
    codec: Codec[Item, dict]

    def save(self, record: Item) -> None:
        row = {
            "kind": self.codec.name,
            "record": self.codec.encode(record)
        }

        with self.path.open("a") as file:
            file.write(json.dumps(row) + "\n")

    def fetch(self) -> dict[str, Item]:
        records = {}

        for row in self._read():
            record = self.codec.decode(row["record"])
            records[record.id] = record

        return records

    def _read(self) -> list[dict]:
        if not self.path.exists():
            return []

        with self.path.open() as file:
            rows = [json.loads(line) for line in file]

        return [row for row in rows if row["kind"] == self.codec.name]
