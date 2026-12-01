import subprocess
from dataclasses import dataclass

from brian.protocol.client import Client


@dataclass(frozen=True)
class CommandClient(Client[str, str]):
    command: tuple[str, ...]

    def ask(self, request: str) -> str:
        return (
            subprocess.run(
                self.command,
                input=request,
                stdout=subprocess.PIPE,
                text=True,
                check=True
            ).stdout.strip()
        )
