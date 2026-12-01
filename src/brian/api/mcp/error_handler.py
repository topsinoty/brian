import sys
from dataclasses import dataclass

from brian.protocol.api.error_handler import ErrorHandler


@dataclass(frozen=True)
class StderrErrorHandler(ErrorHandler[str]):
    def handle(self, item: str, error: Exception) -> None:
        print(f"could not remember {item!r}: {error}", file=sys.stderr)
