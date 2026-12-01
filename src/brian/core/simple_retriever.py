from dataclasses import dataclass

from brian.protocol.relayer import Relayer
from brian.protocol.retriever import Retriever
from brian.protocol.reviewer import Reviewer
from brian.protocol.store import Store


@dataclass(frozen=True)
class SimpleRetriever[DataRepr](Retriever[DataRepr]):
    relayer: Relayer
    store: Store
    reviewer: Reviewer

    def retrieve(self, query: DataRepr):
        for information in self.store.fetch_information():
            if query in information.interpretation and self.reviewer.review(information):
                self.relayer.relay(information)
