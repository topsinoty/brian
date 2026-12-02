from dataclasses import replace
from pathlib import Path

from brian.core.engine import Engine
from brian.model.conclusions import Conclusions
from brian.model.cues import Cues
from brian.model.entity import Entity
from brian.model.experience import Experience
from brian.model.information import Information
from brian.model.knowledge import Knowledge
from brian.model.lookup import Lookup
from brian.model.meaning import Meaning
from brian.model.premises import Premises
from brian.model.prompt import Prompt
from brian.model.relations import Relations
from brian.model.relationship import Relationship
from brian.external.codec.json.model import JsonModelCodec
from brian.external.codec.json.text import JsonTextCodec
from brian.external.file_store import FileStore, compact
from brian.external.json_client import JsonClient
from brian.external.policy_reviewer import PolicyReviewer
from brian.model.request import Request
from brian.protocol.client import Client


def interpreting(model: Client[Prompt, str]) -> Client[Request[str], Meaning]:
    return JsonClient(model, JsonTextCodec(), JsonModelCodec(Meaning, "meaning"))


def reasoning(model: Client[Prompt, str]) -> Client[Request[Premises], Conclusions]:
    return JsonClient(model, JsonModelCodec(Premises, "premises"), JsonModelCodec(Conclusions, "conclusions"))


def relating(model: Client[Prompt, str]) -> Client[Request[str], Relations]:
    return JsonClient(model, JsonTextCodec(), JsonModelCodec(Relations, "relations"))


def matching(model: Client[Prompt, str]) -> Client[Request[Lookup], Cues]:
    return JsonClient(model, JsonModelCodec(Lookup, "lookup"), JsonModelCodec(Cues, "cues"))


def build_engine(path: Path, source: str, model: Client[Prompt, str]) -> Engine[str]:
    compact(path)
    experiences = FileStore(path, JsonModelCodec(Experience[str], "experience"))
    information = FileStore(path, JsonModelCodec(Information, "information"))
    knowledge = FileStore(path, JsonModelCodec(Knowledge, "knowledge"))
    entities = FileStore(path, JsonModelCodec(Entity, "entity"))
    relationships = FileStore(path, JsonModelCodec(Relationship, "relationship"))
    matcher = matching(model)
    reviewer = PolicyReviewer[str]()

    return Engine(
        source=source,
        experiences=experiences,
        information=information,
        knowledge=knowledge,
        entities=entities,
        relationships=relationships,
        reviewer=reviewer,
        interpreter=interpreting(model),
        reasoner=reasoning(model),
        relater=relating(model),
        matcher=matcher,
        identifier=matcher,
    )


def with_model(engine: Engine[str], source: str, model: Client[Prompt, str]) -> Engine[str]:
    matcher = matching(model)
    return replace(
        engine,
        source=source,
        interpreter=interpreting(model),
        reasoner=reasoning(model),
        relater=relating(model),
        matcher=matcher,
        identifier=matcher,
    )
