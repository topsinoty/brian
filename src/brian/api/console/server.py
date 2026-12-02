from dataclasses import dataclass

from brian.api.console.session import ConsoleSession
from brian.protocol.api.authenticator import Authenticator
from brian.protocol.api.error_handler import ErrorHandler
from brian.protocol.api.server import Server
from brian.protocol.client import ClientError


@dataclass(frozen=True)
class ConsoleServer(Server):
    session: ConsoleSession
    authenticator: Authenticator[str]
    error_handler: ErrorHandler[str]
    caller: str

    def serve(self) -> None:
        if not self.authenticator.authenticate(self.caller):
            print(f"{self.caller} may not use this Brian.")
            return

        print("Tell Brian something, or ask with a question mark. An empty line ends.")

        try:
            while True:
                line = input("> ").strip()

                if not line:
                    break

                self._handle(line)
        except (EOFError, KeyboardInterrupt):
            print()

    def _handle(self, line: str) -> None:
        try:
            self.session.receive(line)
        except ClientError as error:
            print(self.error_handler.handle(error))
