from pathlib import Path

from brian.external.command_client import CommandClient
from brian.external.console_relayer import ConsoleRelayer
from brian.external.file_store import FileStore
from brian.external.json_client import JsonClient
from brian.external.policy_reviewer import PolicyReviewer
from brian.external.codec.json.conclusions import JsonConclusionsCodec
from brian.external.codec.json.entity import JsonEntityCodec
from brian.external.codec.json.experience import JsonExperienceCodec
from brian.external.codec.json.information import JsonInformationCodec
from brian.external.codec.json.knowledge import JsonKnowledgeCodec
from brian.external.codec.json.meaning import JsonMeaningCodec
from brian.external.codec.json.premises import JsonPremisesCodec
from brian.external.codec.json.relations import JsonRelationsCodec
from brian.external.codec.json.relationship import JsonRelationshipCodec
from brian.external.codec.json.text import JsonTextCodec
from brian.core.engine import Engine
from brian.core.simple_retriever import SimpleRetriever


def main():
    source = "console"
    relayer = ConsoleRelayer()
    path = Path("memory.jsonl")
    experiences = FileStore(path, JsonExperienceCodec())
    information = FileStore(path, JsonInformationCodec())
    knowledge = FileStore(path, JsonKnowledgeCodec())
    entities = FileStore(path, JsonEntityCodec())
    relationships = FileStore(path, JsonRelationshipCodec())

    pi = CommandClient(('pi', '-p'))
    interpreter = JsonClient(pi, JsonTextCodec(), JsonMeaningCodec())
    reasoner = JsonClient(pi, JsonPremisesCodec(), JsonConclusionsCodec())
    relater = JsonClient(pi, JsonTextCodec(), JsonRelationsCodec())

    reviewer = PolicyReviewer[str]()

    engine = Engine(
        source=source,
        experiences=experiences,
        information=information,
        knowledge=knowledge,
        entities=entities,
        relationships=relationships,
        reviewer=reviewer,
        interpreter=interpreter,
        reasoner=reasoner,
        relater=relater,
    )
    retriever = SimpleRetriever(relayer, information, reviewer)

    engine.receive(
        "John lives in Tallinn",
        "Tallinn is the capital of Estonia",
        "John moved from Tallinn to Helsinki",
        "John moved from Tallinn to Helsinki",
    )

    retriever.retrieve("Tallinn")


if __name__ == '__main__':
    main()
