from dataclasses import dataclass

from brian.api.mcp.presentation import present
from brian.external.agent_client import AgentClient
from brian.protocol.api.endpoint import Endpoint
from brian.protocol.receiver import Receiver


@dataclass(frozen=True)
class RememberEndpoint(Endpoint[str, str]):
    receiver: Receiver[str]
    agent: AgentClient
    name: str = "remember"
    description: str = (
        "Remember one plain statement worth keeping across conversations, "
        "such as a fact, a preference, a decision, or what was done. "
        "Brian may ask you to interpret, relate, or reason about it; answer each request with the answer tool "
        "until Brian says it is remembered."
    )

    def handle(self, statement: str) -> str:
        turn = self.agent.start(self._remember, statement)
        return present(turn)

    def _remember(self, statement: str) -> str:
        self.receiver.receive(statement)
        return "Remembered."
