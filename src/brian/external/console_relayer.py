from dataclasses import dataclass

from brian.model.recollection import Recollection
from brian.protocol.relayer import Relayer


@dataclass(frozen=True)
class ConsoleRelayer(Relayer):
    def relay(self, recollection: Recollection) -> None:
        if not recollection.entities:
            print("Nothing recalled.")
            return

        names = {entity.id: entity.name for entity in recollection.entities}

        for relationship in recollection.relationships:
            subject = names[relationship.subject]
            target = names[relationship.target]
            line = f"relationship: {subject} {relationship.kind} {target} (holds: {relationship.holds})"
            print(self._mark(line, relationship.id, recollection))

        for information in recollection.information:
            line = f"information: {information.interpretation.statement}"
            print(self._mark(line, information.id, recollection))

        for knowledge in recollection.knowledge:
            line = f"knowledge: {knowledge.statement} (because: {knowledge.reasoning})"
            print(self._mark(line, knowledge.id, recollection))

    def _mark(self, line: str, record_id: str, recollection: Recollection) -> str:
        if record_id not in recollection.outdated:
            return line

        replacements = [each.statement for each in recollection.knowledge if record_id in each.supersedes]

        if not replacements:
            return f"{line} [outdated]"

        return f"{line} [outdated, replaced by: {'; '.join(replacements)}]"
