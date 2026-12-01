from pathlib import Path

from brian.api.console.session import ConsoleSession
from brian.api.wiring import build_engine
from brian.external.command_client import CommandClient
from brian.external.console_relayer import ConsoleRelayer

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
    session = ConsoleSession(brian=engine, relayer=ConsoleRelayer())

    print("Tell Brian something, or ask with a question mark. An empty line ends.")

    try:
        while True:
            line = input("> ").strip()

            if not line:
                break

            try:
                session.receive(line)
            except Exception as error:
                print(f"could not handle {line!r}: {error}")
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == '__main__':
    main()
