from dataclasses import dataclass

from brian.external.description import describe
from brian.protocol.api.endpoint import Endpoint
from brian.protocol.api.worker import Worker
from brian.protocol.retriever import Retriever


@dataclass(frozen=True)
class RememberEndpoint(Endpoint[str, str]):
    worker: Worker[str]
    name: str = "remember"
    description: str = (
        "Remember one plain statement worth keeping across conversations, "
        "such as a fact, a preference, a decision, or what was done. "
        "Returns at once; Brian understands it in the background."
    )

    def handle(self, statement: str) -> str:
        self.worker.submit(statement)
        return "Remembering."


@dataclass(frozen=True)
class RecallEndpoint(Endpoint[str, str]):
    retriever: Retriever[str]
    worker: Worker[str]
    name: str = "recall"
    description: str = (
        "Recall what Brian remembers about something. "
        "Ask a question that names what it is about. "
        "Returns relationships, information, and knowledge, marking what is outdated and what replaced it."
    )

    def handle(self, question: str) -> str:
        recollection = self.retriever.retrieve(question)
        lines = describe(recollection)
        remembering = self.worker.pending

        if remembering:
            lines = lines + (f"Still remembering {remembering} statement(s); recall again for what they add.",)

        return "\n".join(lines)
