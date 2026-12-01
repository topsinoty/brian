from pathlib import Path

from brian.core.client_interpreter import ClientInterpreter
from brian.external.command_client import CommandClient
from brian.external.console_relayer import ConsoleRelayer
from brian.external.file_store import FileStore
from brian.core.policy_reviewer import PolicyReviewer
from brian.core.simple_rememberer import SimpleRememberer
from brian.core.simple_retriever import SimpleRetriever
from brian.core.string_receiver import StringReceiver
from brian.protocol.store import Store


def is_new(store: Store, source: str, data: str) -> bool:
    seen = [(experience.data, experience.source) for experience in store.fetch_experiences()]
    return (data, source) not in seen


def main():
    source = "console"
    relayer = ConsoleRelayer()
    store = FileStore(Path("memory.jsonl"))

    client = CommandClient(
        (
            'pi', '-p', 'Interpret the data below. State the entities, their relationships, when they hold,'
                            'and how certain they are. Do not add anything the data does not support. '
                            "Reply with the interpretation only.\n\n"
        )
    )
    interpreter = ClientInterpreter(client, name="pi")

    reviewer = PolicyReviewer(
        data_policy={
            "no-duplicates": lambda data: is_new(store, source, data)
        },
        information_policy={}
    )

    rememberer = SimpleRememberer(store)
    receiver = StringReceiver(rememberer, reviewer, interpreter, source)
    retriever = SimpleRetriever(relayer, store, reviewer)

    receiver.receive("Hello, world")
    receiver.receive("Hello, world", "Hello, Brian")
    receiver.receive("The sky is blue", "Grass is green", "Snow is white")

    receiver.receive(
        "John lives in Tallinn",
        "John studies computer science",
        "John plays basketball",
        "Sarah lives in Tartu",
        "Sarah studies mathematics",
    )

    receiver.receive(
        "Tallinn is the capital of Estonia",
        "Tartu is a city in Estonia",
        "Estonia is in Europe",
    )

    receiver.receive(
        "Python is a programming language",
        "Java is a programming language",
        "A python is a snake",
    )

    receiver.receive(
        "John lives in Helsinki",
        "John moved from Tallinn to Helsinki",
        "John previously lived in Tallinn",
    )

    receiver.receive(
        "The server runs PostgreSQL",
        "Brian uses the server",
        "The server is no longer operational",
    )

    receiver.receive(
        "Sarah might move to Germany",
        "Sarah wants to visit France",
        "Sarah has never been to Germany",
    )

    retriever.retrieve("hello")
    retriever.retrieve("Hello")
    retriever.retrieve("world")
    retriever.retrieve("John")
    retriever.retrieve("Sarah")
    retriever.retrieve("Tallinn")
    retriever.retrieve("Estonia")
    retriever.retrieve("programming")
    retriever.retrieve("Python")
    retriever.retrieve("python")
    retriever.retrieve("server")
    retriever.retrieve("Germany")
    retriever.retrieve("Where does John live?")
    retriever.retrieve("Who studies mathematics?")
    retriever.retrieve("Which countries has Sarah visited?")
    retriever.retrieve("Is Brian operational?")
    retriever.retrieve("nonexistent")
    retriever.retrieve("")
    retriever.retrieve(" ")


if __name__ == '__main__':
    main()
