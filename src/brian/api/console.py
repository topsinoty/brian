from pathlib import Path

from brian.external.command_client import CommandClient
from brian.external.console_relayer import ConsoleRelayer
from brian.external.file_store import FileStore
from brian.external.json_client import JsonClient
from brian.external.policy_reviewer import PolicyReviewer
from brian.external.codec.json.conclusions import JsonConclusionsCodec
from brian.external.codec.json.cues import JsonCuesCodec
from brian.external.codec.json.entity import JsonEntityCodec
from brian.external.codec.json.experience import JsonExperienceCodec
from brian.external.codec.json.information import JsonInformationCodec
from brian.external.codec.json.knowledge import JsonKnowledgeCodec
from brian.external.codec.json.lookup import JsonLookupCodec
from brian.external.codec.json.meaning import JsonMeaningCodec
from brian.external.codec.json.premises import JsonPremisesCodec
from brian.external.codec.json.relations import JsonRelationsCodec
from brian.external.codec.json.relationship import JsonRelationshipCodec
from brian.external.codec.json.text import JsonTextCodec
from brian.core.engine import Engine


def main():
    source = "console"
    relayer = ConsoleRelayer()
    path = Path("memory.jsonl")
    experiences = FileStore(path, JsonExperienceCodec())
    information = FileStore(path, JsonInformationCodec())
    knowledge = FileStore(path, JsonKnowledgeCodec())
    entities = FileStore(path, JsonEntityCodec())
    relationships = FileStore(path, JsonRelationshipCodec())

    pi = CommandClient(
        (
            "pi", "-p",
            "--no-tools", "--no-extensions", "--no-mcp", "--no-skills", "--no-prompt-templates",
            "--no-context-files", "--no-themes", "--no-session", "--offline",
            "--thinking", "off",
            "--system-prompt", "You are part of a memory system. Answer every request with one JSON object only.",
        )
    )
    interpreter = JsonClient(pi, JsonTextCodec(), JsonMeaningCodec())
    reasoner = JsonClient(pi, JsonPremisesCodec(), JsonConclusionsCodec())
    relater = JsonClient(pi, JsonTextCodec(), JsonRelationsCodec())
    matcher = JsonClient(pi, JsonLookupCodec(), JsonCuesCodec())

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
        matcher=matcher,
    )

    print("Tell Brian something, or ask with a question mark. An empty line ends.")

    try:
        while True:
            line = input("> ").strip()

            if not line:
                break

            if line.endswith("?"):
                print("recalling...")
                relayer.relay(engine.retrieve(line))
            else:
                print("remembering...")
                engine.receive(line)
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == '__main__':
    main()
