import json
import os
import subprocess
from dataclasses import dataclass

from brian.model.prompt import Prompt
from brian.protocol.client import Client, ClientError


@dataclass(frozen=True)
class CommandClient(Client[Prompt, str]):
    command: tuple[str, ...]

    @property
    def name(self) -> str:
        return self.command[0]

    def ask(self, request: Prompt) -> str:
        answer_schema = json.dumps(request.answer_schema, separators=(",", ":"))
        environment = os.environ | {"BRIAN_ANSWER_SCHEMA": answer_schema}

        try:
            completed = subprocess.run(
                self.command,
                input=request.text,
                stdout=subprocess.PIPE,
                text=True,
                check=True,
                env=environment
            )
        except subprocess.CalledProcessError as error:
            raise ClientError(f"{self.name} exited with status {error.returncode}") from error

        return completed.stdout.strip()
