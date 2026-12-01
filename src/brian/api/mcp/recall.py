from dataclasses import dataclass

from brian.api.mcp.presentation import present
from brian.external.agent_client import AgentClient
from brian.external.description import describe
from brian.protocol.api.endpoint import Endpoint
from brian.protocol.retriever import Retriever


@dataclass(frozen=True)
class RecallEndpoint(Endpoint[str, str]):
    retriever: Retriever[str]
    agent: AgentClient
    name: str = "recall"
    description: str = (
        "Recall what Brian remembers about something. "
        "Ask a question that names what it is about. "
        "Brian may ask you to match the question to what it knows; answer with the answer tool. "
        "Returns relationships, information, and knowledge, marking what is outdated and what replaced it."
    )

    def handle(self, question: str) -> str:
        turn = self.agent.start(self._recall, question)
        return present(turn)

    def _recall(self, question: str) -> str:
        recollection = self.retriever.retrieve(question)
        lines = describe(recollection)
        return "\n".join(lines)
