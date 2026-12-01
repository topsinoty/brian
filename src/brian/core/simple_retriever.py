from dataclasses import dataclass

from protocol.relayer import Relayer
from protocol.retriever import Retriever
from protocol.reviewer import Reviewer
from protocol.storage import Store


@dataclass(frozen=True)
class SimpleRetriever[DataRepr, Information](Retriever[DataRepr, Information]):
    relayer: Relayer[Information]
    store: Store[Information]
    reviewer: Reviewer[DataRepr, Information]

    def retrieve(self, query: DataRepr):
        for data in self.store.fetch():
            if query in data and self.reviewer.review(data):
                self.relayer.relay(data)
