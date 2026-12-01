import os
import signal
from pathlib import Path

import uvicorn
from mcp.server.mcpserver import MCPServer

from brian.api.mcp.endpoints import RecallEndpoint, RememberEndpoint
from brian.api.mcp.error_handler import StderrErrorHandler
from brian.api.wiring import build_engine
from brian.external.thread_worker import ThreadWorker
from brian.protocol.api.endpoint import Endpoint

INSTRUCTIONS = Path(__file__).with_name("instructions.md").read_text()


def memory_path() -> Path:
    configured = os.environ.get("BRIAN_MEMORY", "")

    if configured:
        return Path(configured)

    return Path.home() / ".brian" / "memory.jsonl"


def drain_after_exit_signal() -> None:
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    signal.signal(signal.SIGINT, signal.SIG_IGN)


def serve(server: MCPServer) -> None:
    host = os.environ.get("BRIAN_HOST", "127.0.0.1")
    port = int(os.environ.get("BRIAN_PORT", "7337"))
    app = server.streamable_http_app(host=host)
    config = uvicorn.Config(app, host=host, port=port, timeout_graceful_shutdown=5)
    drain_after_exit_signal()
    uvicorn.Server(config).run()


def main() -> None:
    path = memory_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    engine = build_engine(path, "mcp")

    worker = ThreadWorker(receiver=engine, error_handler=StderrErrorHandler())
    worker.start()

    endpoints: tuple[Endpoint[str, str], ...] = (
        RememberEndpoint(worker=worker),
        RecallEndpoint(retriever=engine, worker=worker),
    )

    server = MCPServer(name="brian", instructions=INSTRUCTIONS)

    for endpoint in endpoints:
        server.add_tool(endpoint.handle, name=endpoint.name, description=endpoint.description)

    serve(server)
    worker.stop()
