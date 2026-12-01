from pathlib import Path

from brian.core.client_interpreter import ClientInterpreter
from brian.core.client_reasoner import ClientReasoner
from brian.external.command_client import CommandClient
from brian.external.console_relayer import ConsoleRelayer
from brian.external.file_store import FileStore
from brian.external.json_client import JsonClient
from brian.external.codec.json.conclusions import JsonConclusionsCodec
from brian.external.codec.json.entity import JsonEntityCodec
from brian.external.codec.json.experience import JsonExperienceCodec
from brian.external.codec.json.information import JsonInformationCodec
from brian.external.codec.json.meaning import JsonMeaningCodec
from brian.external.codec.json.knowledge import JsonKnowledgeCodec
from brian.external.codec.json.relationship import JsonRelationshipCodec
from brian.core.policy_reviewer import PolicyReviewer
from brian.core.simple_rememberer import SimpleRememberer
from brian.core.simple_retriever import SimpleRetriever
from brian.core.string_receiver import StringReceiver
from brian.model.experience import Experience
from brian.protocol.store import Store


def is_new(store: Store[Experience], source: str, data: str) -> bool:
    seen = [
        (experience.data, experience.source)
        for experience in store.fetch().values()
    ]
    return (data, source) not in seen


def main():
    source = "console"
    relayer = ConsoleRelayer()
    path = Path("memory.jsonl")
    experiences = FileStore(path, JsonExperienceCodec())
    information = FileStore(path, JsonInformationCodec(JsonMeaningCodec()))
    knowledge = FileStore(path, JsonKnowledgeCodec(JsonRelationshipCodec()))
    entities = FileStore(path, JsonEntityCodec())


    pi = CommandClient(('pi', '-p'))
    interpreter = ClientInterpreter(JsonClient(pi), JsonMeaningCodec(), name="pi")
    reasoner = ClientReasoner(
        JsonClient(pi),
        JsonMeaningCodec(),
        JsonConclusionsCodec(JsonRelationshipCodec()),
        name="pi",
    )

    reviewer = PolicyReviewer(
        data_policy={
            "no-duplicates": lambda data: is_new(experiences, source, data)
        },
        information_policy={}
    )

    rememberer = SimpleRememberer(experiences, information, knowledge, entities)
    receiver = StringReceiver(rememberer, reviewer, interpreter, reasoner, source)
    retriever = SimpleRetriever(relayer, information, reviewer)

    retriever.retrieve("Tallinn")


if __name__ == '__main__':
    main()
