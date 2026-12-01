from pathlib import Path
from queue import Queue
from threading import Thread

from brian.api.wiring import build_engine
from brian.core.engine import Engine
from brian.external.console_relayer import ConsoleRelayer

def work(engine: Engine[str], relayer: ConsoleRelayer, pending: Queue[str]) -> None:
    while True:
        line = pending.get()

        try:
            if line.endswith("?"):
                relayer.relay(engine.retrieve(line))
            else:
                engine.receive(line)
                print(f"remembered: {line}")
        except Exception as error:
            print(f"could not handle {line!r}: {error}")

        pending.task_done()


def main():
    source = "console"
    relayer = ConsoleRelayer()
    path = Path("memory.jsonl")
    engine = build_engine(path, source)

    pending: Queue[str] = Queue()
    worker = Thread(target=work, args=(engine, relayer, pending), daemon=True)
    worker.start()

    print("Tell Brian something, or ask with a question mark. An empty line ends.")

    try:
        while True:
            line = input("> ").strip()

            if not line:
                break

            pending.put(line)
    except (EOFError, KeyboardInterrupt):
        print()

    try:
        pending.join()
    except KeyboardInterrupt:
        print()


if __name__ == '__main__':
    main()
