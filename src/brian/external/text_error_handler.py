from dataclasses import dataclass

from brian.protocol.api.error_handler import ErrorHandler
from brian.protocol.client import ClientError


@dataclass(frozen=True)
class TextErrorHandler(ErrorHandler[str]):
    def handle(self, error: ClientError) -> str:
        return f"Brian could not finish: {error}"
