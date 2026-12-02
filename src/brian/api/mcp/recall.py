from dataclasses import dataclass

from brian.external.agent_client import AgentClient
from brian.model.recollection import Recollection
from brian.model.turn import Turn
from brian.protocol.api.endpoint import Endpoint
from brian.protocol.api.presenter import Presenter
from brian.protocol.retriever import Retriever


@dataclass(frozen=True)
class RecallEndpoint(Endpoint[str, str]):
    retriever: Retriever[str]
    agent: AgentClient
    turn_presenter: Presenter[Turn, str]
    recollection_presenter: Presenter[Recollection, str]

    @property
    def name(self) -> str:
        return "recall"

    @property
    def description(self) -> str:
        return (
            "Recall what Brian remembers about something. "
            "Ask a question that names what it is about. "
            "Brian may ask you to match the question to what it knows; answer with the answer tool. "
            "Returns relationships, information, and knowledge, marking what is outdated and what replaced it."
        )

    def handle(self, question: str) -> str:
        turn = self.agent.start(self._recall, question)
        return self.turn_presenter.present(turn)

    def _recall(self, question: str) -> str:
        recollection = self.retriever.retrieve(question)
        return self.recollection_presenter.present(recollection)
