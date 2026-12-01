from dataclasses import dataclass, field
from queue import Queue
from threading import Thread

from brian.protocol.api.error_handler import ErrorHandler
from brian.protocol.api.lifecycle import Lifecycle
from brian.protocol.api.worker import Worker
from brian.protocol.receiver import Receiver


@dataclass(frozen=True)
class ThreadWorker[Item](Worker[Item], Lifecycle):
    receiver: Receiver[Item]
    error_handler: ErrorHandler[Item]
    _pending: Queue[Item] = field(default_factory=Queue, init=False, repr=False)

    @property
    def pending(self) -> int:
        return self._pending.unfinished_tasks

    def submit(self, item: Item) -> None:
        self._pending.put(item)

    def start(self) -> None:
        thread = Thread(target=self._work, daemon=True)
        thread.start()

    def stop(self) -> None:
        self._pending.join()

    def _work(self) -> None:
        while True:
            item = self._pending.get()

            try:
                self.receiver.receive(item)
            except Exception as error:
                self.error_handler.handle(item, error)

            self._pending.task_done()
