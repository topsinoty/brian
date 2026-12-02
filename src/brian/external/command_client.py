import subprocess
from dataclasses import dataclass

from brian.protocol.client import Client, ClientError


@dataclass(frozen=True)
class CommandClient(Client[str, str]):
    command: tuple[str, ...]

    @property
    def name(self) -> str:
        return self.command[0]

    def ask(self, request: str) -> str:
        try:
            completed = subprocess.run(
                self.command,
                input=request,
                stdout=subprocess.PIPE,
                text=True,
                check=True
            )
        except subprocess.CalledProcessError as error:
            raise ClientError(f"{self.name} exited with status {error.returncode}") from error

        return completed.stdout.strip()
