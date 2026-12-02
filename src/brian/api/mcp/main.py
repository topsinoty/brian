import os
import shlex
from pathlib import Path
from threading import Thread

from mcp.server.auth.settings import AuthSettings, ClientRegistrationOptions, RevocationOptions
from mcp.server.mcpserver import MCPServer
from pydantic import AnyHttpUrl

from brian.api.mcp.answer import AnswerEndpoint
from brian.api.mcp.recall import RecallEndpoint
from brian.api.mcp.relearn import RelearnEndpoint
from brian.api.mcp.remember import RememberEndpoint
from brian.api.mcp.server import McpServer
from brian.api.mcp.turn_presenter import TurnPresenter
from brian.api.wiring import build_engine, with_model
from brian.core.engine import Engine
from brian.external.agent_client import AgentClient
from brian.external.command_client import CommandClient
from brian.external.github_authorization import GithubAuthorization
from brian.external.recollection_presenter import RecollectionPresenter
from brian.external.text_error_handler import TextErrorHandler

INSTRUCTIONS = Path(__file__).with_name("instructions.md").read_text()


def memory_path() -> Path:
    configured = os.environ.get("BRIAN_MEMORY", "")

    if configured:
        return Path(configured)

    return Path.home() / ".brian" / "memory.jsonl"


def github_authorization(url: str) -> GithubAuthorization:
    return GithubAuthorization(
        url=url,
        client_id=os.environ["BRIAN_GITHUB_CLIENT_ID"],
        client_secret=os.environ["BRIAN_GITHUB_CLIENT_SECRET"],
        owner=os.environ["BRIAN_OWNER"],
    )


def auth_settings(url: str) -> AuthSettings:
    return AuthSettings(
        issuer_url=AnyHttpUrl(url),
        resource_server_url=AnyHttpUrl(f"{url}/mcp"),
        client_registration_options=ClientRegistrationOptions(enabled=True),
        revocation_options=RevocationOptions(enabled=True),
    )


def sleep(engine: Engine[str]) -> None:
    command = os.environ.get("BRIAN_SLEEP_COMMAND", "")

    if not command:
        return

    model = CommandClient(tuple(shlex.split(command)))
    sleeper = with_model(engine, "sleep", model)
    interval = float(os.environ.get("BRIAN_SLEEP_INTERVAL", "600"))
    thread = Thread(target=sleeper.sleep, args=(interval, engine.premise_limit), daemon=True)
    thread.start()


def main() -> None:
    url = os.environ["BRIAN_URL"]
    path = memory_path()
    path.parent.mkdir(parents=True, exist_ok=True)

    agent = AgentClient(error_handler=TextErrorHandler())
    engine = build_engine(path, "mcp", agent)

    turn_presenter = TurnPresenter()
    remember = RememberEndpoint(receiver=engine, agent=agent, turn_presenter=turn_presenter)
    recall = RecallEndpoint(
        retriever=engine,
        agent=agent,
        turn_presenter=turn_presenter,
        recollection_presenter=RecollectionPresenter(),
    )
    answer = AnswerEndpoint(agent=agent, turn_presenter=turn_presenter)
    relearn = RelearnEndpoint(brian=engine, agent=agent, turn_presenter=turn_presenter)

    authorization = github_authorization(url)
    server = MCPServer(
        name="brian",
        instructions=INSTRUCTIONS,
        auth_server_provider=authorization,
        auth=auth_settings(url),
    )
    server.custom_route("/callback", methods=["GET"])(authorization.callback)
    server.add_tool(remember.handle, name=remember.name, description=remember.description)
    server.add_tool(recall.handle, name=recall.name, description=recall.description)
    server.add_tool(answer.handle, name=answer.name, description=answer.description)
    server.add_tool(relearn.handle, name=relearn.name, description=relearn.description)
    sleep(engine)

    host = os.environ.get("BRIAN_HOST", "127.0.0.1")
    port = int(os.environ.get("BRIAN_PORT", "7337"))
    McpServer(server=server, url=url, host=host, port=port).serve()
