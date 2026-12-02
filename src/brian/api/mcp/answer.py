from dataclasses import dataclass

from brian.external.agent_client import AgentClient
from brian.model.reply import Reply
from brian.model.turn import Turn
from brian.protocol.api.endpoint import Endpoint
from brian.protocol.api.presenter import Presenter


@dataclass(frozen=True)
class AnswerEndpoint(Endpoint[Reply, str]):
    agent: AgentClient
    turn_presenter: Presenter[Turn, str]

    @property
    def name(self) -> str:
        return "answer"

    @property
    def description(self) -> str:
        return (
            "Answer a request Brian asked during remember, recall, or relearn. "
            "Give the conversation id Brian named and only the JSON object the request asks for."
        )

    def handle(self, reply: Reply) -> str:
        if not self.agent.is_open(reply.conversation):
            return f"No open conversation {reply.conversation}."

        turn = self.agent.reply(reply.conversation, reply.answer)
        return self.turn_presenter.present(turn)
