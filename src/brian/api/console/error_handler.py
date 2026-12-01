from dataclasses import dataclass

from brian.protocol.api.error_handler import ErrorHandler


@dataclass(frozen=True)
class ConsoleErrorHandler(ErrorHandler[str]):
    def handle(self, item: str, error: Exception) -> None:
        print(f"could not handle {item!r}: {error}")
