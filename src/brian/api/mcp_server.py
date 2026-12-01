import os
import sys
from dataclasses import dataclass
from hmac import compare_digest
from pathlib import Path
from queue import Queue
from threading import Thread

from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver import MCPServer

from brian.api.wiring import build_engine
from brian.core.engine import Engine
from brian.external.description import describe

INSTRUCTIONS = Path(__file__).with_name("instructions.md").read_text()

REMEMBER = (
    "Remember one plain statement worth keeping across conversations, "
    "such as a fact, a preference, a decision, or what was done. "
    "Returns at once; Brian understands it in the background."
)

RECALL = (
    "Recall what Brian remembers about something. "
    "Ask a question that names what it is about. "
    "Returns relationships, information, and knowledge, marking what is outdated and what replaced it."
)


def memory_path() -> Path:
    configured = os.environ.get("BRIAN_MEMORY", "")

    if configured:
        return Path(configured)

    return Path.home() / ".brian" / "memory.jsonl"


@dataclass(frozen=True)
class StaticTokenVerifier:
    token: str

    async def verify_token(self, token: str) -> AccessToken | None:
        if not compare_digest(token, self.token):
            return None

        return AccessToken(token=token, client_id="brian", scopes=[])


def open_server(token: str) -> MCPServer:
    url = os.environ.get("BRIAN_URL", "http://127.0.0.1:8000")
    auth = AuthSettings(issuer_url=url, resource_server_url=f"{url}/mcp", validate_token_resource=False)
    verifier = StaticTokenVerifier(token)
    return MCPServer(name="brian", instructions=INSTRUCTIONS, auth=auth, token_verifier=verifier)


def serve_open(server: MCPServer) -> None:
    host = os.environ.get("BRIAN_HOST", "127.0.0.1")
    port = int(os.environ.get("BRIAN_PORT", "8000"))
    server.run("streamable-http", host=host, port=port)


def work(engine: Engine[str], pending: Queue[str]) -> None:
    while True:
        statement = pending.get()

        try:
            engine.receive(statement)
        except Exception as error:
            print(f"could not remember {statement!r}: {error}", file=sys.stderr)

        pending.task_done()


def main() -> None:
    path = memory_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    engine = build_engine(path, "mcp")

    pending: Queue[str] = Queue()
    worker = Thread(target=work, args=(engine, pending), daemon=True)
    worker.start()

    token = os.environ.get("BRIAN_TOKEN", "")

    if token:
        server = open_server(token)
    else:
        server = MCPServer(name="brian", instructions=INSTRUCTIONS)

    @server.tool(description=REMEMBER)
    def remember(statement: str) -> str:
        pending.put(statement)
        return "Remembering."

    @server.tool(description=RECALL)
    def recall(question: str) -> str:
        recollection = engine.retrieve(question)
        lines = describe(recollection)
        remembering = pending.unfinished_tasks

        if remembering:
            lines = lines + (f"Still remembering {remembering} statement(s); recall again for what they add.",)

        return "\n".join(lines)

    if token:
        serve_open(server)
    else:
        server.run()
