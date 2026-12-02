import json
from dataclasses import dataclass, field
from pathlib import Path
from threading import Lock

from brian.protocol.codec import Codec
from brian.protocol.record import Record
from brian.protocol.store import Store


def compact(path: Path) -> None:
    if not path.exists():
        return

    with path.open() as file:
        rows = [json.loads(line) for line in file]

    latest = {(row["kind"], row["record"]["id"]): row for row in rows}
    compacted = path.with_suffix(".compacting")

    with compacted.open("w") as file:
        for row in latest.values():
            file.write(json.dumps(row) + "\n")

    compacted.replace(path)


@dataclass(frozen=True)
class FileStore[Item: Record](Store[Item]):
    path: Path
    codec: Codec[Item]
    _records: dict[str, Item] = field(default_factory=dict, init=False, repr=False)
    _lock: Lock = field(default_factory=Lock, init=False, repr=False)

    def __post_init__(self) -> None:
        for row in self._read():
            record = self.codec.decode(row["record"])
            self._records[record.id] = record

    def save(self, record: Item) -> None:
        row = {
            "kind": self.codec.name,
            "record": self.codec.encode(record)
        }

        with self._lock:
            with self.path.open("a") as file:
                file.write(json.dumps(row) + "\n")

            self._records[record.id] = record

    def fetch(self) -> dict[str, Item]:
        with self._lock:
            return dict(self._records)

    def _read(self) -> list[dict]:
        if not self.path.exists():
            return []

        with self.path.open() as file:
            rows = [json.loads(line) for line in file]

        return [row for row in rows if row["kind"] == self.codec.name]
