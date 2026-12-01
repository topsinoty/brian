from dataclasses import dataclass

from brian.model.recollection import Recollection
from brian.protocol.relayer import Relayer


@dataclass(frozen=True)
class ConsoleRelayer(Relayer):
    def relay(self, recollection: Recollection) -> None:
        names = {entity.id: entity.name for entity in recollection.entities}

        for relationship in recollection.relationships:
            subject = names[relationship.subject]
            target = names[relationship.target]
            print(f"relationship: {subject} {relationship.kind} {target} (holds: {relationship.holds})")

        for information in recollection.information:
            print(f"information: {information.interpretation.statement}")

        for knowledge in recollection.knowledge:
            print(f"knowledge: {knowledge.statement} (because: {knowledge.reasoning})")
