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
from brian.model.relations import Relations
from brian.model.relationship import Relationship
from brian.external.codec.json.model import JsonModelCodec
from brian.external.codec.json.text import JsonTextCodec
from brian.external.file_store import FileStore
from brian.external.json_client import JsonClient
from brian.external.policy_reviewer import PolicyReviewer
from brian.protocol.client import Client


def build_engine(path: Path, source: str, model: Client[str, str]) -> Engine[str]:
    experiences = FileStore(path, JsonModelCodec(Experience[str], "experience"))
    information = FileStore(path, JsonModelCodec(Information, "information"))
    knowledge = FileStore(path, JsonModelCodec(Knowledge, "knowledge"))
    entities = FileStore(path, JsonModelCodec(Entity, "entity"))
    relationships = FileStore(path, JsonModelCodec(Relationship, "relationship"))

    text = JsonTextCodec()
    interpreter = JsonClient(model, text, JsonModelCodec(Meaning, "meaning"))
    reasoner = JsonClient(model, JsonModelCodec(Premises, "premises"), JsonModelCodec(Conclusions, "conclusions"))
    relater = JsonClient(model, text, JsonModelCodec(Relations, "relations"))
    matcher = JsonClient(model, JsonModelCodec(Lookup, "lookup"), JsonModelCodec(Cues, "cues"))

    reviewer = PolicyReviewer[str]()

    return Engine(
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
        identifier=matcher,
    )
