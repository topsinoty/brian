from dataclasses import dataclass

from brian.api.mcp.presentation import present
from brian.external.agent_client import AgentClient
from brian.model.reply import Reply
from brian.protocol.api.endpoint import Endpoint


@dataclass(frozen=True)
class AnswerEndpoint(Endpoint[Reply, str]):
    agent: AgentClient
    name: str = "answer"
    description: str = (
        "Answer a request Brian asked during remember or recall. "
        "Give the conversation id Brian named and only the JSON object it asked for."
    )

    def handle(self, reply: Reply) -> str:
        if not self.agent.is_open(reply.conversation):
            return f"No open conversation {reply.conversation}."

        turn = self.agent.reply(reply.conversation, reply.answer)
        return present(turn)
