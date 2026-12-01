from pathlib import Path

from brian.api.console.error_handler import ConsoleErrorHandler
from brian.api.console.session import ConsoleSession
from brian.api.wiring import build_engine
from brian.external.console_relayer import ConsoleRelayer
from brian.external.thread_worker import ThreadWorker


def main():
    source = "console"
    relayer = ConsoleRelayer()
    path = Path("memory.jsonl")
    engine = build_engine(path, source)

    session = ConsoleSession(brian=engine, relayer=relayer)
    worker = ThreadWorker(receiver=session, error_handler=ConsoleErrorHandler())
    worker.start()

    print("Tell Brian something, or ask with a question mark. An empty line ends.")

    try:
        while True:
            line = input("> ").strip()

            if not line:
                break

            worker.submit(line)
    except (EOFError, KeyboardInterrupt):
        print()

    try:
        worker.stop()
    except KeyboardInterrupt:
        print()


if __name__ == '__main__':
    main()
