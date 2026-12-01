from dataclasses import dataclass
from uuid import NAMESPACE_OID, uuid5

from brian.model.conclusion import Conclusion
from brian.model.information import Information
from brian.model.knowledge import Knowledge
from brian.model.request import Request
from brian.protocol.client import Client
from brian.protocol.codec import Codec
from brian.protocol.reasoner import Reasoner


@dataclass(frozen=True)
class ClientReasoner[Interpretation, Content, Encoded](Reasoner[Interpretation, Content]):
    client: Client[Request[Encoded, Encoded], Encoded]
    interpretation_codec: Codec[Interpretation, Encoded]
    conclusions_codec: Codec[tuple[Conclusion[Content], ...], Encoded]
    name: str = ''
    task: str = (
        "Establish knowledge from the interpretation: the relationships it states between entities in the world. "
        "The data, the text and the interpretation are not entities. "
        "Do not add anything the interpretation does not support."
    )

    def reason(self, information: Information[Interpretation]) -> tuple[Knowledge[Content], ...]:
        data = self.interpretation_codec.encode(information.interpretation)
        request = Request(task=self.task, encoding=self.conclusions_codec.encoding, data=data)
        reply = self.client.ask(request)
        established = []

        for conclusion in self.conclusions_codec.decode(reply):
            knowledge = Knowledge(
                id=str(uuid5(NAMESPACE_OID, "knowledge:" + repr(conclusion.content))),
                content=conclusion.content,
                basis=(information.id,),
                reasoning=conclusion.reasoning,
                reasoner=self.name,
            )
            established.append(knowledge)

        return tuple(established)
