import json
from dataclasses import dataclass
from pathlib import Path

from brian.model.experience import Experience
from brian.model.information import Information
from brian.protocol.store import Store


@dataclass(frozen=True)
class FileStore(Store):
    path: Path

    def store_experience(self, experience: Experience) -> None:
        self._write({
            "kind": "experience",
            "id": experience.id,
            "data": experience.data,
            "source": experience.source,
            "encountered_at": experience.encountered_at,
        })

    def fetch_experiences(self) -> tuple[Experience, ...]:
        experiences = []

        for row in self._read("experience"):
            experiences.append(
                Experience(
                    id=row["id"],
                    data=row["data"],
                    source=row["source"],
                    encountered_at=row["encountered_at"],
                )
            )

        return tuple(experiences)

    def store_information(self, information: Information) -> None:
        self._write({
            "kind": "information",
            "experience": information.experience,
            "interpretation": information.interpretation,
            "interpreter": information.interpreter,
        })

    def fetch_information(self) -> tuple[Information, ...]:
        information = []

        for row in self._read("information"):
            information.append(
                Information(
                    experience=row["experience"],
                    interpretation=row["interpretation"],
                    interpreter=row["interpreter"],
                )
            )

        return tuple(information)

    def _write(self, row: dict) -> None:
        with self.path.open("a") as file:
            file.write(json.dumps(row) + "\n")

    def _read(self, kind: str) -> list[dict]:
        if not self.path.exists():
            return []

        with self.path.open() as file:
            rows = [json.loads(line) for line in file]

        return [row for row in rows if row["kind"] == kind]
