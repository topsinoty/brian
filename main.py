"""
 get data -> store data -> retrieve data -> review data
"""
from typing import Callable


class Receiver:
    def __init__(self, r: "Rememberer"):
        self.rememberer = r

    def receive(self, *data):
        for d in data:
            self.rememberer.remember(d)


class Rememberer:
    def __init__(self, s: "Storage", r: "Reviewer"):
        self.storage = s
        self.reviewer = r

    def remember(self, data):
        if self.reviewer.review(data):
            self.storage.store(data)


class Retriever:
    def __init__(self, s: "Storage", r: "Relayer"):
        self.storage = s
        self.error_relayer = r

    def retrieve(self, query):
        for data in self.storage.read():
            if query in data:
                self.error_relayer.relay(data)


class Relayer:
    def __init__(self, output=print):
        self.output = output

    def relay(self, data):
        self.output(data)


Policy = Callable[[str], bool]


class Reviewer:
    def __init__(self, policies: dict[str, Policy], r: Relayer):
        self.policies = policies
        self.relayer = r

    def review(self, data: str):
        for policy, fn in self.policies.items():
            if not fn(data):
                self.relayer.relay(f"Policy: {policy} failed")
                return False
        return True


class Storage:
    def __init__(self):
        self.storage = []

    def store(self, data):
        self.storage.append(data)

    def read(self):
        return tuple(self.storage)


# func relateData() {
#
# }
#
# func reasonData() {
#
# }
#
# func relearnData() {
#
# }
#
# func reviewData() {
#
# }

def no_duplicate(s: Storage):
    return lambda data: data not in s.read()


if __name__ == '__main__':
    storage = Storage()
    relayer = Relayer(print)


    reviewer = Reviewer({
        "no-duplicates": no_duplicate(storage),
        "not-blank": lambda data: data.strip() != "",
    }, relayer)

    rememberer = Rememberer(storage, reviewer)
    receiver = Receiver(rememberer)
    retriever = Retriever(storage, relayer)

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
