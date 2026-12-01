import os

from brian.api.console.error_handler import ConsoleErrorHandler
from brian.api.console.session import ConsoleSession
from brian.external.mcp_tool_client import McpToolClient
from brian.external.thread_worker import ThreadWorker


def main():
    url = os.environ.get("BRIAN_URL", "http://127.0.0.1:7337/mcp")
    remember = McpToolClient(url=url, tool="remember", argument="statement")
    recall = McpToolClient(url=url, tool="recall", argument="question")

    session = ConsoleSession(remember=remember, recall=recall)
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
