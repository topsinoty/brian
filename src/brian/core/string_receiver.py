from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import NAMESPACE_OID, uuid4, uuid5

from brian.model.entity import Entity
from brian.model.experience import Experience
from brian.model.information import Information
from brian.model.meaning import Meaning
from brian.model.relationship import Relationship
from brian.protocol.interpreter import Interpreter
from brian.protocol.reasoner import Reasoner
from brian.protocol.receiver import Receiver
from brian.protocol.rememberer import Rememberer
from brian.protocol.reviewer import Reviewer


@dataclass(frozen=True)
class StringReceiver(Receiver[str]):
    rememberer: Rememberer
    reviewer: Reviewer[str]
    interpreter: Interpreter[str, Meaning]
    reasoner: Reasoner[Meaning, Relationship]
    source: str

    def receive(self, *data):
        for d in data:
            is_valid = self.reviewer.validate(d)

            experience = Experience(
                id=str(uuid4()),
                data=d,
                source=self.source,
                encountered_at=datetime.now(UTC).isoformat(),
            )
            self.rememberer.remember_experience(experience)

            information_id = str(uuid5(NAMESPACE_OID, d))

            if not is_valid:
                self.rememberer.remember_repeat(information_id, experience.id)
                continue

            information = Information(
                id=information_id,
                basis=(experience.id,),
                interpretation=self.interpreter.interpret(d),
                interpreter=self.interpreter.name,
            )
            self.rememberer.remember_information(information)

            for knowledge in self.reasoner.reason(information):
                self.rememberer.remember_knowledge(knowledge)

                relationship = knowledge.content

                for name in (relationship.subject, relationship.target):
                    entity = Entity(
                        id=str(uuid5(NAMESPACE_OID, "entity:" + name)),
                        name=name,
                        knowledge=(knowledge.id,),
                    )
                    self.rememberer.remember_entity(entity)
