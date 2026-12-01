from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import uuid4

from brian.core.identity import entity_id, information_id, knowledge_id, relationship_id
from brian.model.conclusion import Conclusion
from brian.model.entity import Entity
from brian.model.experience import Experience
from brian.model.information import Information
from brian.model.knowledge import Knowledge
from brian.model.meaning import Meaning
from brian.model.premises import Premises
from brian.model.recollection import Recollection
from brian.model.relation import Relation
from brian.model.relationship import Relationship
from brian.model.request import Request
from brian.protocol.brian import Brian
from brian.protocol.client import Client
from brian.protocol.record import Derived
from brian.protocol.reviewer import Reviewer
from brian.protocol.store import Store


def append(ids: tuple[str, ...], more: tuple[str, ...]) -> tuple[str, ...]:
    unseen = tuple(i for i in more if i not in ids)
    return ids + unseen


def is_blank(text: str) -> bool:
    return text.strip() == ""


@dataclass(frozen=True)
class Engine[Data](Brian[Data, str]):
    source: str
    experiences: Store[Experience[Data]]
    information: Store[Information]
    knowledge: Store[Knowledge]
    entities: Store[Entity]
    relationships: Store[Relationship]
    reviewer: Reviewer[Data]
    interpreter: Client[Request[Data], Meaning]
    reasoner: Client[Request[Premises], tuple[Conclusion, ...]]
    relater: Client[Request[str], tuple[Relation, ...]]
    interpretation_task: str = (
        "Interpret the data within the context it is read in. "
        "Do not add anything the data does not support."
    )
    reasoning_task: str = (
        "Derive knowledge from the premises: what follows from them, not what they already state. "
        "Cite in basis the ids of the information and knowledge each conclusion rests on. "
        "Do not add anything the premises do not support."
    )
    relating_task: str = (
        "State the relationships between entities in the world that the statement expresses."
    )

    def receive(self, *data: Data) -> None:
        for item in data:
            experience = Experience(
                id=str(uuid4()),
                data=item,
                source=self.source,
                encountered_at=datetime.now(UTC).isoformat(),
            )
            self._remember(experience)

    def retrieve(self, query: str) -> Recollection:
        named = self._named(query)
        relationships = self._touching(named)
        entities = self._reach(named, relationships)
        connections = self._connections_of(entities, relationships)
        information = self._recall_information(connections)
        knowledge = self._recall_knowledge(connections)
        return Recollection(entities, relationships, information, knowledge)

    def _named(self, query: str) -> tuple[Entity, ...]:
        words = query.lower()
        known = self.entities.fetch().values()
        return tuple(entity for entity in known if entity.name.lower() in words)

    def _touching(self, entities: tuple[Entity, ...]) -> tuple[Relationship, ...]:
        ids = tuple(entity.id for entity in entities)
        known = self.relationships.fetch().values()
        return tuple(each for each in known if each.subject in ids or each.target in ids)

    def _reach(self, named: tuple[Entity, ...], relationships: tuple[Relationship, ...]) -> tuple[Entity, ...]:
        ids = tuple(entity.id for entity in named)

        for relationship in relationships:
            ids = append(ids, (relationship.subject, relationship.target))

        known = self.entities.fetch()
        return tuple(known[i] for i in ids if i in known)

    def _connections_of(
        self,
        entities: tuple[Entity, ...],
        relationships: tuple[Relationship, ...],
    ) -> tuple[str, ...]:
        connections: tuple[str, ...] = ()

        for entity in entities:
            connections = append(connections, entity.basis)

        for relationship in relationships:
            connections = append(connections, relationship.basis)

        return connections

    def _recall_information(self, connections: tuple[str, ...]) -> tuple[Information, ...]:
        known = self.information.fetch()
        recalled = tuple(known[i] for i in connections if i in known)
        return tuple(each for each in recalled if self.reviewer.review(each))

    def _recall_knowledge(self, connections: tuple[str, ...]) -> tuple[Knowledge, ...]:
        known = self.knowledge.fetch()
        return tuple(known[i] for i in connections if i in known)

    def _remember(self, experience: Experience[Data]) -> None:
        self.experiences.save(experience)

        if self._repeat(experience):
            return

        if not self.reviewer.validate(experience.data):
            return

        meaning = self._interpret(experience.data)

        if is_blank(meaning.statement):
            return

        information = self._inform(meaning, experience)
        entities = self._relate(information.interpretation.statement, (information.id,))
        premises = self._premises(information, entities)
        knowledge = self._reason(premises)

        for derived in knowledge:
            self._relate(derived.statement, (derived.id,))

    def _repeat(self, experience: Experience[Data]) -> bool:
        repeated_id = information_id(experience.data)
        known = self.information.fetch()

        if repeated_id not in known:
            return False

        repeated = known[repeated_id]
        repeat = repeated._replace(basis=(experience.id,))
        self._integrate(self.information, repeat)
        return True

    def _interpret(self, data: Data) -> Meaning:
        request = Request(task=self.interpretation_task, data=data)
        return self.interpreter.ask(request)

    def _inform(self, meaning: Meaning, experience: Experience[Data]) -> Information:
        information = Information(
            id=information_id(experience.data),
            basis=(experience.id,),
            interpretation=meaning,
            interpreter=self.interpreter.name,
        )
        return self._integrate(self.information, information)

    def _relate(self, statement: str, basis: tuple[str, ...]) -> tuple[Entity, ...]:
        request = Request(task=self.relating_task, data=statement)
        relations = self.relater.ask(request)
        entities: list[Entity] = []

        for relation in relations:
            if not self._accepts_relation(relation):
                continue

            subject = self._mention(relation.subject, basis)
            target = self._mention(relation.target, basis)
            relationship = Relationship(
                id=relationship_id(relation),
                subject=subject.id,
                kind=relation.kind,
                target=target.id,
                holds=relation.holds,
                basis=basis,
            )
            self._integrate(self.relationships, relationship)
            entities.append(subject)
            entities.append(target)

        return tuple(entities)

    def _accepts_relation(self, relation: Relation) -> bool:
        names = (relation.subject, relation.kind, relation.target)
        blanks = [name for name in names if is_blank(name)]
        return not blanks

    def _mention(self, name: str, basis: tuple[str, ...]) -> Entity:
        entity = Entity(id=entity_id(name), name=name, basis=basis)
        return self._integrate(self.entities, entity)

    def _premises(self, information: Information, entities: tuple[Entity, ...]) -> Premises:
        connections = self._connections(information, entities)
        known_information = self.information.fetch()
        known_knowledge = self.knowledge.fetch()
        related_information = tuple(known_information[i] for i in connections if i in known_information)
        related_knowledge = tuple(known_knowledge[i] for i in connections if i in known_knowledge)
        return Premises(information, related_information, related_knowledge)

    def _connections(self, information: Information, entities: tuple[Entity, ...]) -> tuple[str, ...]:
        connections: tuple[str, ...] = ()

        for entity in entities:
            connections = append(connections, entity.basis)

        return tuple(i for i in connections if i != information.id)

    def _reason(self, premises: Premises) -> tuple[Knowledge, ...]:
        request = Request(task=self.reasoning_task, data=premises)
        conclusions = self.reasoner.ask(request)
        given = self._given(premises)
        stated = self._stated(premises)
        knowledge: list[Knowledge] = []

        for conclusion in conclusions:
            if not self._accepts_conclusion(conclusion, given, stated):
                continue

            derived = Knowledge(
                id=knowledge_id(conclusion.statement),
                statement=conclusion.statement,
                basis=conclusion.basis,
                reasoning=conclusion.reasoning,
                reasoner=self.reasoner.name,
            )
            knowledge.append(self._integrate(self.knowledge, derived))

        return tuple(knowledge)

    def _given(self, premises: Premises) -> tuple[str, ...]:
        information = (premises.information,) + premises.related_information
        information_ids = tuple(each.id for each in information)
        knowledge_ids = tuple(each.id for each in premises.related_knowledge)
        return information_ids + knowledge_ids

    def _stated(self, premises: Premises) -> tuple[str, ...]:
        information = (premises.information,) + premises.related_information
        information_statements = tuple(each.interpretation.statement for each in information)
        knowledge_statements = tuple(each.statement for each in premises.related_knowledge)
        return information_statements + knowledge_statements

    def _accepts_conclusion(
        self,
        conclusion: Conclusion,
        given: tuple[str, ...],
        stated: tuple[str, ...],
    ) -> bool:
        if is_blank(conclusion.statement) or is_blank(conclusion.reasoning):
            return False

        if conclusion.statement in stated:
            return False

        if not conclusion.basis:
            return False

        unknown = [i for i in conclusion.basis if i not in given]
        return not unknown

    def _integrate[Item: Derived](self, store: Store[Item], record: Item) -> Item:
        known = store.fetch()

        if record.id in known:
            existing = known[record.id]
            basis = append(existing.basis, record.basis)

            if basis == existing.basis:
                return existing

            record = existing._replace(basis=basis)

        store.save(record)
        return record
