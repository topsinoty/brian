from dataclasses import dataclass

from brian.model.turn import Turn
from brian.protocol.api.presenter import Presenter


@dataclass(frozen=True)
class TurnPresenter(Presenter[Turn, str]):
    def present(self, item: Turn) -> str:
        if item.finished:
            return item.text

        return (
            f"Brian asks (conversation {item.conversation}). "
            "Answer it yourself with the answer tool: give this conversation id and only the JSON object "
            "the request asks for.\n\n"
            f"{item.text}"
        )
