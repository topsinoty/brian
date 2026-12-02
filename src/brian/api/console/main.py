import getpass
from pathlib import Path

from brian.api.console.local_authenticator import LocalAuthenticator
from brian.api.console.server import ConsoleServer
from brian.api.console.session import ConsoleSession
from brian.api.wiring import build_engine
from brian.external.command_client import CommandClient
from brian.external.console_relayer import ConsoleRelayer
from brian.external.recollection_presenter import RecollectionPresenter
from brian.external.text_error_handler import TextErrorHandler

PI = (
    "pi", "-p",
    "--no-tools", "--no-extensions", "--no-mcp", "--no-skills", "--no-prompt-templates",
    "--no-context-files", "--no-themes", "--no-session", "--offline",
    "--thinking", "off",
    "--system-prompt", "You are part of a memory system. Answer every request with one JSON object only.",
)


def main():
    path = Path("memory.jsonl")
    pi = CommandClient(PI)
    engine = build_engine(path, "console", pi)

    relayer = ConsoleRelayer(presenter=RecollectionPresenter())
    session = ConsoleSession(brian=engine, relayer=relayer)

    user = getpass.getuser()
    server = ConsoleServer(
        session=session,
        authenticator=LocalAuthenticator(user=user),
        error_handler=TextErrorHandler(),
        caller=user,
    )
    server.serve()


if __name__ == '__main__':
    main()
