from dataclasses import dataclass

from protocol.relayer import Relayer
from protocol.retriever import Retriever
from protocol.storage import Store


@dataclass(frozen=True)
class SimpleRetriever[DataRepr, Information](Retriever[DataRepr, Information]):
    relayer: Relayer[Information]
    store: Store[Information]

    def retrieve(self, query: DataRepr):
        for data in self.store.fetch():
            if query in data:
                self.relayer.relay(data)
