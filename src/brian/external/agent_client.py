from contextvars import ContextVar
from dataclasses import dataclass, field
from queue import Empty, Queue
from threading import Thread
from typing import Callable
from uuid import uuid4

from brian.model.prompt import Prompt
from brian.model.turn import Turn
from brian.protocol.api.error_handler import ErrorHandler
from brian.protocol.client import Client, ClientError


type Work[Data] = Callable[[Data], str]


def conversation_var() -> ContextVar[str]:
    return ContextVar("conversation")


@dataclass(frozen=True)
class AgentClient(Client[Prompt, str]):
    error_handler: ErrorHandler[str]
    reply_timeout: int = 300
    _conversation: ContextVar[str] = field(default_factory=conversation_var, init=False, repr=False)
    _turns: dict[str, Queue[Turn]] = field(default_factory=dict, init=False, repr=False)
    _replies: dict[str, Queue[str]] = field(default_factory=dict, init=False, repr=False)

    @property
    def name(self) -> str:
        return "agent"

    def ask(self, request: Prompt) -> str:
        conversation = self._conversation.get()
        turn = Turn(conversation=conversation, text=request.text, finished=False)
        self._turns[conversation].put(turn)

        try:
            return self._replies[conversation].get(timeout=self.reply_timeout)
        except Empty as error:
            raise ClientError(f"the agent did not answer within {self.reply_timeout} seconds") from error

    def start[Data](self, work: Work[Data], data: Data) -> Turn:
        conversation = uuid4().hex[:8]
        self._turns[conversation] = Queue()
        self._replies[conversation] = Queue()

        thread = Thread(target=self._run, args=(conversation, work, data), daemon=True)
        thread.start()
        return self._next(conversation)

    def is_open(self, conversation: str) -> bool:
        return conversation in self._replies

    def reply(self, conversation: str, answer: str) -> Turn:
        self._replies[conversation].put(answer)
        return self._next(conversation)

    def _run[Data](self, conversation: str, work: Work[Data], data: Data) -> None:
        self._conversation.set(conversation)

        try:
            result = work(data)
        except ClientError as error:
            result = self.error_handler.handle(error)

        turn = Turn(conversation=conversation, text=result, finished=True)
        self._turns[conversation].put(turn)

    def _next(self, conversation: str) -> Turn:
        turn = self._turns[conversation].get()

        if turn.finished:
            self._turns.pop(conversation, None)
            self._replies.pop(conversation, None)

        return turn
