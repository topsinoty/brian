from dataclasses import dataclass

from brian.model.recollection import Recollection
from brian.protocol.api.presenter import Presenter


@dataclass(frozen=True)
class RecollectionPresenter(Presenter[Recollection, str]):
    def present(self, item: Recollection) -> str:
        if not item.entities:
            return "Nothing recalled."

        names = {entity.id: entity.name for entity in item.entities}
        lines: list[str] = []

        for relationship in item.relationships:
            subject = names[relationship.subject]
            target = names[relationship.target]
            line = f"relationship: {subject} {relationship.kind} {target} (holds: {relationship.holds})"
            lines.append(self._mark(line, relationship.id, item))

        for information in item.information:
            line = f"information: {information.interpretation.statement}"
            lines.append(self._mark(line, information.id, item))

        for knowledge in item.knowledge:
            line = f"knowledge: {knowledge.statement} (because: {knowledge.reasoning})"
            lines.append(self._mark(line, knowledge.id, item))

        return "\n".join(lines)

    def _mark(self, line: str, record_id: str, recollection: Recollection) -> str:
        if record_id in recollection.unsupported:
            return f"{line} [unsupported: what it rests on no longer holds; it may still hold]"

        if record_id not in recollection.outdated:
            return line

        replacements = [each.statement for each in recollection.knowledge if record_id in each.supersedes]

        if not replacements:
            return f"{line} [outdated]"

        return f"{line} [outdated, replaced by: {'; '.join(replacements)}]"
