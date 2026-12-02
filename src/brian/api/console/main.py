import getpass
import shlex

from brian.api.console.local_authenticator import LocalAuthenticator
from brian.api.console.server import ConsoleServer
from brian.api.console.session import ConsoleSession
from brian.api.console.settings import ConsoleSettings
from brian.api.wiring import build_engine
from brian.external.command_client import CommandClient
from brian.external.console_relayer import ConsoleRelayer
from brian.external.recollection_presenter import RecollectionPresenter
from brian.external.text_error_handler import TextErrorHandler


def main():
    settings = ConsoleSettings()
    model = CommandClient(tuple(shlex.split(settings.model_command)))
    engine = build_engine(settings.memory, "console", model)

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
