from dataclasses import dataclass

from brian.model.entity import Entity
from brian.model.experience import Experience
from brian.model.information import Information
from brian.model.knowledge import Knowledge
from brian.protocol.rememberer import Rememberer
from brian.protocol.store import Store


def append(ids: tuple[str, ...], more: tuple[str, ...]) -> tuple[str, ...]:
    unseen = tuple(i for i in more if i not in ids)
    return ids + unseen


@dataclass(frozen=True)
class SimpleRememberer(Rememberer):
    experiences: Store[Experience]
    information: Store[Information]
    knowledge: Store[Knowledge]
    entities: Store[Entity]

    def remember_experience(self, experience: Experience) -> None:
        self.experiences.save(experience)

    def remember_information(self, information: Information) -> None:
        known = self.information.fetch()

        if information.id in known:
            existing = known[information.id]
            basis = append(existing.basis, information.basis)
            information = existing._replace(basis=basis)

        self.information.save(information)

    def remember_repeat(self, information: str, experience: str) -> None:
        known = self.information.fetch()

        if information not in known:
            return

        existing = known[information]
        basis = append(existing.basis, (experience,))
        self.information.save(existing._replace(basis=basis))

    def remember_knowledge(self, knowledge: Knowledge) -> None:
        known = self.knowledge.fetch()

        if knowledge.id in known:
            existing = known[knowledge.id]
            basis = append(existing.basis, knowledge.basis)
            knowledge = existing._replace(basis=basis)

        self.knowledge.save(knowledge)

    def remember_entity(self, entity: Entity) -> None:
        known = self.entities.fetch()

        if entity.id in known:
            existing = known[entity.id]
            knowledge = append(existing.knowledge, entity.knowledge)
            entity = existing._replace(knowledge=knowledge)

        self.entities.save(entity)
