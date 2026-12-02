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
            "Work it out yourself and reply with the answer tool, giving only the JSON object.\n\n"
            f"{item.text}"
        )
