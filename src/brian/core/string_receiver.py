from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import uuid4

from brian.model.experience import Experience
from brian.model.information import Information
from brian.protocol.interpreter import Interpreter
from brian.protocol.receiver import Receiver
from brian.protocol.rememberer import Rememberer
from brian.protocol.reviewer import Reviewer


@dataclass(frozen=True)
class StringReceiver(Receiver[str]):
    rememberer: Rememberer
    reviewer: Reviewer[str]
    interpreter: Interpreter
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

            if not is_valid:
                continue

            information = Information(
                experience=experience.id,
                interpretation=self.interpreter.interpret(d),
                interpreter=self.interpreter.name,
            )
            self.rememberer.remember_information(information)
