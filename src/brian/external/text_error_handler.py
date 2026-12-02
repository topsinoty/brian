from dataclasses import dataclass

from brian.protocol.api.error_handler import ErrorHandler


@dataclass(frozen=True)
class TextErrorHandler(ErrorHandler[str]):
    def handle(self, error: Exception) -> str:
        return f"Brian could not finish: {error}"
