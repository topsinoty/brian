from dataclasses import dataclass

from brian.external.agent_client import AgentClient
from brian.model.turn import Turn
from brian.protocol.api.endpoint import Endpoint
from brian.protocol.api.presenter import Presenter
from brian.protocol.brian import Brian


@dataclass(frozen=True)
class RelearnEndpoint(Endpoint[int, str]):
    brian: Brian[str, str]
    agent: AgentClient
    turn_presenter: Presenter[Turn, str]

    @property
    def name(self) -> str:
        return "relearn"

    @property
    def description(self) -> str:
        return (
            "Have Brian reconsider what it holds where what surrounds it has changed, up to limit pieces "
            "of information. Brian asks you to reason again; answer each request with the answer tool."
        )

    def handle(self, limit: int) -> str:
        turn = self.agent.start(self._relearn, limit)
        return self.turn_presenter.present(turn)

    def _relearn(self, limit: int) -> str:
        reconsidered = self.brian.relearn(limit)
        return f"Reconsidered {reconsidered} piece(s) of information."
