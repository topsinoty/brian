import os
import sys
from pathlib import Path
from queue import Queue
from threading import Thread

from mcp.server.mcpserver import MCPServer

from brian.api.wiring import build_engine
from brian.core.engine import Engine
from brian.external.description import describe

INSTRUCTIONS = (
    "Brian is your long-term memory across conversations. "
    "Remember what is worth keeping: facts about the user, their preferences and decisions, "
    "and what you did for them. Recall before answering anything that may depend on earlier work."
)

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

    server.run()
