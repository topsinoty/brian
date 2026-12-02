import time
from dataclasses import dataclass, field
from datetime import UTC, datetime
from difflib import get_close_matches
from threading import Lock
from uuid import uuid4

from brian.core.identity import canonical, entity_id, information_id, knowledge_id, relationship_id, words_of
from brian.model.conclusion import Conclusion
from brian.model.conclusions import Conclusions
from brian.model.cues import Cues
from brian.model.entity import Entity
from brian.model.experience import Experience
from brian.model.information import Information
from brian.model.knowledge import Knowledge
from brian.model.lookup import Lookup
from brian.model.meaning import Meaning
from brian.model.premises import Premises
from brian.model.recollection import Recollection
from brian.model.relation import Relation
from brian.model.relations import Relations
from brian.model.relationship import Relationship
from brian.model.request import Request
from brian.protocol.brian import Brian
from brian.protocol.client import Client, ClientError
from brian.protocol.record import Derived
from brian.protocol.reviewer import Reviewer
from brian.protocol.store import Store


def append(ids: tuple[str, ...], more: tuple[str, ...]) -> tuple[str, ...]:
    appended = ids

    for each in more:
        if each not in appended:
            appended = appended + (each,)

    return appended


def is_blank(text: str) -> bool:
    return text.strip() == ""


def cleaned(cues: tuple[str, ...]) -> tuple[str, ...]:
    normalized = tuple(" ".join(words_of(cue)) for cue in cues)
    kept = tuple(cue for cue in normalized if not is_blank(cue))
    return append((), kept)


def brings_to_mind(entity: Entity, words: tuple[str, ...]) -> bool:
    terms = (entity.name,) + entity.cues
    distinctive: tuple[str, ...] = ()

    for term in terms:
        term_words = words_of(term)
        present = [word for word in term_words if word in words]

        if term_words and len(present) == len(term_words):
            return True

        distinctive = distinctive + tuple(word for word in term_words if len(word) > 2)

    for word in words:
        if get_close_matches(word, distinctive, n=1, cutoff=0.85):
            return True

    return False


def connections_of(
    entities: tuple[Entity, ...],
    relationships: tuple[Relationship, ...],
) -> tuple[str, ...]:
    connections: tuple[str, ...] = ()

    for entity in entities:
        connections = append(connections, entity.basis)

    for relationship in relationships:
        connections = append(connections, relationship.basis)

    return connections


def derived_from(knowledge: Knowledge, connections: tuple[str, ...]) -> bool:
    cited = knowledge.basis + knowledge.supersedes
    shared = [i for i in cited if i in connections]
    return bool(shared)


def rests_only_on(relationship: Relationship, superseded: tuple[str, ...]) -> bool:
    still_holding = [i for i in relationship.basis if i not in superseded]
    return not still_holding


def known_as(name: str, known: dict[str, Entity]) -> tuple[Entity, ...]:
    forms = (canonical(name), " ".join(words_of(name)))
    cued: list[Entity] = []

    for entity in known.values():
        matching = [form for form in forms if form in entity.cues]

        if matching:
            cued.append(entity)

    return tuple(cued[:1])


def candidates_for(name: str, known: dict[str, Entity]) -> tuple[Entity, ...]:
    distinctive = [word for word in words_of(canonical(name)) if len(word) > 2]
    candidates: list[Entity] = []

    for entity in known.values():
        terms = words_of(canonical(entity.name))

        for cue in entity.cues:
            terms = terms + words_of(canonical(cue))

        shared = [word for word in distinctive if word in terms]

        if shared:
            candidates.append(entity)

    return tuple(candidates)


def accepts_relation(relation: Relation) -> bool:
    names = (relation.subject, relation.kind, relation.target)
    blanks = [name for name in names if is_blank(name)]
    return not blanks


def superseded_by(knowledge: tuple[Knowledge, ...]) -> tuple[str, ...]:
    superseded: tuple[str, ...] = ()

    for derived in knowledge:
        superseded = append(superseded, derived.supersedes)

    return superseded


def given_ids(premises: Premises) -> tuple[str, ...]:
    information = (premises.information,) + premises.related_information
    information_ids = tuple(each.id for each in information)
    knowledge_ids = tuple(each.id for each in premises.related_knowledge)
    return information_ids + knowledge_ids


def stated_in(premises: Premises) -> tuple[str, ...]:
    information = (premises.information,) + premises.related_information
    return tuple(each.interpretation.statement for each in information)


def accepts_conclusion(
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

    if knowledge_id(conclusion.statement) in conclusion.basis:
        return False

    cited = conclusion.basis + conclusion.supersedes
    unknown = [i for i in cited if i not in given]
    return not unknown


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
    reasoner: Client[Request[Premises], Conclusions]
    relater: Client[Request[str], Relations]
    matcher: Client[Request[Lookup], Cues]
    identifier: Client[Request[Lookup], Cues]
    premise_limit: int = 10
    interpretation_task: str = (
        "An interpretation is a reading of data that states what the data says, the context it is read in, "
        "and what it leaves open.\n"
        "Interpret the data.\n"
        "- State only what the data supports.\n"
        "- Record anything missing or ambiguous as a gap. NEVER fill a gap with a guess."
    )
    reasoning_task: str = (
        "Knowledge is a statement established from information and other knowledge, with a basis and a reason.\n"
        "Derive knowledge from the premises: conclude what follows from them, NEVER what a premise already states.\n"
        "- basis MUST cite the ids of the given information and knowledge the conclusion rests on, and only those.\n"
        "- supersedes MUST cite the ids of given information or knowledge the conclusion shows no longer hold. "
        "Leave it empty otherwise.\n"
        "- reasoning states in one sentence why the conclusion follows.\n"
        "- If a given knowledge statement still holds, conclude it again with exactly the same statement.\n"
        "- Only when something given was already wrong when it was produced, not when the world has since changed, "
        "you may also conclude what that mistake teaches about the interpreter or reasoner named on it.\n"
        "Conclude nothing the premises do not support. An empty list is a valid answer."
    )
    relating_task: str = (
        "A relationship is a link of a given kind from one entity to another. "
        "An entity is a particular that information and knowledge are about.\n"
        "State every relationship the statement expresses between entities.\n"
        "- What an entity is or has, its kind or an attribute, is a relationship too: "
        "\"Miso is a grey tabby\" relates Miso, kind \"is a\", to grey tabby.\n"
        "- kind names the link in a few words and MUST NOT repeat the target.\n"
        "- holds says when the relationship holds. One that no longer holds MUST say so.\n"
        "- Keep negation: a relationship the statement denies MUST say it does not hold.\n"
        "- Give each entity the cues that bring it to mind: aliases, pronouns, and attributes.\n"
        "State only what the statement supports. Answer with an empty list only when it relates nothing."
    )
    matching_task: str = (
        "A cue is a reference in a question to a known entity.\n"
        "Find the cues in the query: name each known entity the query refers to by meaning, "
        "and give the words of the query that refer to it.\n"
        "Name only entities from the given names. An empty list is a valid answer."
    )
    identifying_task: str = (
        "Two names identify the same entity when they refer to one and the same particular, "
        "not to related ones.\n"
        "Name the one entity from the given names that is the same entity as the query.\n"
        "If none is, answer with an empty list."
    )
    merging: Lock = field(default_factory=Lock, repr=False)
    _considered: dict[str, tuple[str, ...]] = field(default_factory=dict, init=False, repr=False)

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
        cued = self._cued(query)

        if not cued:
            cued = self._match(query)

        relationships = self._touching(cued)
        entities = self._reach(cued, relationships)
        connections = connections_of(entities, relationships)
        information = self._recall_information(connections)
        knowledge = self._recall_knowledge(connections)
        outdated = self._outdated(information, knowledge)
        unsupported = self._unsupported(relationships)
        return Recollection(
            entities=entities,
            relationships=relationships,
            information=information,
            knowledge=knowledge,
            outdated=outdated,
            unsupported=unsupported,
        )

    def relearn(self, limit: int) -> int:
        entities = tuple(self.entities.fetch().values())
        reconsidered = 0

        for information in self.information.fetch().values():
            if reconsidered >= limit:
                break

            mentioned = tuple(entity for entity in entities if information.id in entity.basis)

            if self._considered.get(information.id) == self._surroundings(information, mentioned):
                continue

            if self._reconsider(information, mentioned):
                reconsidered += 1

        return reconsidered

    def sleep(self, interval: float, limit: int) -> None:
        while True:
            time.sleep(interval)
            self.relearn(limit)

    def _cued(self, query: str) -> tuple[Entity, ...]:
        words = words_of(query)
        known = self.entities.fetch().values()
        return tuple(entity for entity in known if brings_to_mind(entity, words))

    def _match(self, query: str) -> tuple[Entity, ...]:
        known = {entity.name: entity for entity in self.entities.fetch().values()}

        if not known:
            return ()

        lookup = Lookup(query=query, names=tuple(known))
        request = Request(task=self.matching_task, data=lookup)
        cues = self.matcher.ask(request).cues
        words = words_of(query)
        matched: list[Entity] = []

        for cue in cues:
            if cue.name not in known:
                continue

            pointing = tuple(word for word in cleaned(cue.words) if word in words)
            entity = self._learn(known[cue.name], pointing)
            matched.append(entity)

        return tuple(matched)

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

    def _recall_information(self, connections: tuple[str, ...]) -> tuple[Information, ...]:
        known = self.information.fetch()
        recalled = tuple(known[i] for i in connections if i in known)
        return tuple(each for each in recalled if self.reviewer.review(each))

    def _recall_knowledge(self, connections: tuple[str, ...]) -> tuple[Knowledge, ...]:
        known = self.knowledge.fetch()
        connected = tuple(known[i] for i in connections if i in known)
        derived = tuple(each for each in known.values() if derived_from(each, connections))
        recalled = connected + tuple(each for each in derived if each not in connected)
        return recalled

    def _outdated(self, information: tuple[Information, ...], knowledge: tuple[Knowledge, ...]) -> tuple[str, ...]:
        superseded = self._superseded()
        information_ids = tuple(each.id for each in information)
        knowledge_ids = tuple(each.id for each in knowledge)
        recalled = information_ids + knowledge_ids
        return tuple(i for i in recalled if i in superseded)

    def _unsupported(self, relationships: tuple[Relationship, ...]) -> tuple[str, ...]:
        superseded = self._superseded()
        unsupported = [each.id for each in relationships if rests_only_on(each, superseded)]
        return tuple(unsupported)

    def _superseded(self) -> tuple[str, ...]:
        superseded: tuple[str, ...] = ()

        for knowledge in self.knowledge.fetch().values():
            superseded = append(superseded, knowledge.supersedes)

        return superseded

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
        entities = self._relate(information.interpretation.statement, (information.id,), ())
        self._consider(information, entities)

    def _repeat(self, experience: Experience[Data]) -> bool:
        encountered = repr(experience.data)
        repeated_id = information_id(encountered)
        known = self.information.fetch()

        if repeated_id not in known:
            return False

        repeated = known[repeated_id]
        repeat = repeated.rebased((experience.id,))
        self._integrate(self.information, repeat)
        return True

    def _interpret(self, data: Data) -> Meaning:
        request = Request(task=self.interpretation_task, data=data)
        return self.interpreter.ask(request)

    def _inform(self, meaning: Meaning, experience: Experience[Data]) -> Information:
        encountered = repr(experience.data)
        information = Information(
            id=information_id(encountered),
            basis=(experience.id,),
            interpretation=meaning,
            interpreter=self.interpreter.name,
        )
        return self._integrate(self.information, information)

    def _relate(
        self,
        statement: str,
        basis: tuple[str, ...],
        supersedes: tuple[str, ...],
    ) -> tuple[Entity, ...]:
        request = Request(task=self.relating_task, data=statement)
        relations = self.relater.ask(request).relations
        entities: list[Entity] = []

        for relation in relations:
            if not accepts_relation(relation):
                continue

            subject = self._resolve(relation.subject)
            target = self._resolve(relation.target)
            linked = relationship_id(subject.id, relation.kind, target.id)

            if self._contradicts(linked, supersedes):
                continue

            subject = self._mention(subject, relation.subject, basis, relation.subject_cues)
            target = self._mention(target, relation.target, basis, relation.target_cues)
            relationship = Relationship(
                id=linked,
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

    def _contradicts(self, linked: str, supersedes: tuple[str, ...]) -> bool:
        known = self.relationships.fetch()

        if linked not in known:
            return False

        superseded = [i for i in known[linked].basis if i in supersedes]
        return bool(superseded)

    def _resolve(self, name: str) -> Entity:
        known = self.entities.fetch()
        named = entity_id(name)

        if named in known:
            return known[named]

        cued = known_as(name, known)

        if cued:
            return cued[0]

        identified = self._identify(name, known)

        if identified:
            return identified[0]

        return Entity(id=named, name=name, basis=(), cues=())

    def _identify(self, name: str, known: dict[str, Entity]) -> tuple[Entity, ...]:
        candidates = candidates_for(name, known)

        if not candidates:
            return ()

        by_name = {entity.name: entity for entity in candidates}
        lookup = Lookup(query=name, names=tuple(by_name))
        request = Request(task=self.identifying_task, data=lookup)
        answers = self.identifier.ask(request).cues
        same = [by_name[answer.name] for answer in answers if answer.name in by_name]
        return tuple(same[:1])

    def _mention(
        self,
        entity: Entity,
        name: str,
        basis: tuple[str, ...],
        cues: tuple[str, ...],
    ) -> Entity:
        aliases = cues

        if canonical(name) != canonical(entity.name):
            aliases = (name,) + cues

        mention = Entity(id=entity.id, name=entity.name, basis=basis, cues=cleaned(aliases))
        integrated = self._integrate(self.entities, mention)
        return self._learn(integrated, mention.cues)

    def _learn(self, entity: Entity, cues: tuple[str, ...]) -> Entity:
        with self.merging:
            latest = self.entities.fetch()[entity.id]
            learned = append(latest.cues, cues)

            if learned == latest.cues:
                return latest

            updated = latest.model_copy(update={"cues": learned})
            self.entities.save(updated)
            return updated

    def _reconsider(self, information: Information, entities: tuple[Entity, ...]) -> bool:
        try:
            self._consider(information, entities)
        except ClientError:
            return False

        return True

    def _surroundings(self, information: Information, entities: tuple[Entity, ...]) -> tuple[str, ...]:
        known = self.information.fetch()
        related: tuple[str, ...] = ()

        for entity in entities:
            mentions = tuple(i for i in entity.basis if i in known and i != information.id)
            related = append(related, mentions)

        outdated = self._superseded()
        gone = tuple(i for i in related if i in outdated)
        return related + gone

    def _consider(self, information: Information, entities: tuple[Entity, ...]) -> None:
        surroundings = self._surroundings(information, entities)
        premises = self._premises(information, entities)

        if premises.related_information or premises.related_knowledge:
            self._think(premises)

        self._considered[information.id] = surroundings

    def _think(self, premises: Premises) -> None:
        knowledge = self._reason(premises)
        superseded = superseded_by(knowledge)
        dependents = self._dependents(superseded)

        if dependents:
            related = premises.related_knowledge + knowledge + dependents
            reconsidering = Premises(
                information=premises.information,
                related_information=premises.related_information,
                related_knowledge=tuple({each.id: each for each in related}.values()),
            )
            knowledge = knowledge + self._reason(reconsidering)

        for derived in knowledge:
            self._relate(derived.statement, (derived.id,), derived.supersedes)

    def _dependents(self, superseded: tuple[str, ...]) -> tuple[Knowledge, ...]:
        if not superseded:
            return ()

        outdated = self._superseded()
        dependents: list[Knowledge] = []

        for knowledge in self.knowledge.fetch().values():
            resting = [i for i in knowledge.basis if i in superseded]

            if resting and knowledge.id not in outdated:
                dependents.append(knowledge)

        return tuple(dependents[-self.premise_limit:])

    def _lessons(self) -> tuple[str, ...]:
        known = self.entities.fetch()
        lessons: tuple[str, ...] = ()

        for name in (self.interpreter.name, self.reasoner.name):
            producer = known.get(entity_id(name))

            if producer is not None:
                lessons = append(lessons, producer.basis[-self.premise_limit:])

        return lessons

    def _premises(self, information: Information, entities: tuple[Entity, ...]) -> Premises:
        surrounding = append(self._connections(information, entities), self._lessons())
        connections = tuple(i for i in surrounding if i != information.id)
        known_information = self.information.fetch()
        known_knowledge = self.knowledge.fetch()
        related_information = tuple(known_information[i] for i in connections if i in known_information)
        related_knowledge = tuple(known_knowledge[i] for i in connections if i in known_knowledge)
        return Premises(
            information=information,
            related_information=related_information,
            related_knowledge=related_knowledge,
        )

    def _connections(self, information: Information, entities: tuple[Entity, ...]) -> tuple[str, ...]:
        connections: tuple[str, ...] = ()

        for entity in entities:
            others = tuple(i for i in entity.basis if i != information.id)
            recent = others[-self.premise_limit:]
            connections = append(connections, recent)

        return connections

    def _reason(self, premises: Premises) -> tuple[Knowledge, ...]:
        request = Request(task=self.reasoning_task, data=premises)
        conclusions = self.reasoner.ask(request).conclusions
        given = given_ids(premises)
        stated = stated_in(premises)
        knowledge: list[Knowledge] = []

        for conclusion in conclusions:
            if not accepts_conclusion(conclusion, given, stated):
                continue

            derived = Knowledge(
                id=knowledge_id(conclusion.statement),
                statement=conclusion.statement,
                basis=conclusion.basis,
                reasoning=conclusion.reasoning,
                reasoner=self.reasoner.name,
                supersedes=conclusion.supersedes,
            )
            knowledge.append(self._integrate(self.knowledge, derived))

        return tuple(knowledge)

    def _integrate[Item: Derived](self, store: Store[Item], record: Item) -> Item:
        with self.merging:
            known = store.fetch()

            if record.id in known:
                existing = known[record.id]
                basis = append(existing.basis, record.basis)

                if basis == existing.basis:
                    return existing

                record = existing.rebased(basis)

            store.save(record)
            return record
