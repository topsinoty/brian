from dataclasses import dataclass

from brian.model.information import Information
from brian.model.meaning import Meaning
from brian.protocol.relayer import Relayer
from brian.protocol.retriever import Retriever
from brian.protocol.reviewer import Reviewer
from brian.protocol.store import Store


@dataclass(frozen=True)
class SimpleRetriever(Retriever[str]):
    relayer: Relayer
    store: Store[Information[Meaning]]
    reviewer: Reviewer

    def retrieve(self, query: str):
        for information in self.store.fetch().values():
            if query in information.interpretation.statement and self.reviewer.review(information):
                self.relayer.relay(information)
