from dataclasses import dataclass

from brian.protocol.relayer import Relayer
from brian.protocol.retriever import Retriever
from brian.protocol.reviewer import Reviewer
from brian.protocol.store import Store


@dataclass(frozen=True)
class SimpleRetriever[DataRepr, Information](Retriever[DataRepr, Information]):
    relayer: Relayer[Information]
    store: Store[Information]
    reviewer: Reviewer[DataRepr, Information]

    def retrieve(self, query: DataRepr):
        for data in self.store.fetch():
            if query in data and self.reviewer.review(data):
                self.relayer.relay(data)
