from pathlib import Path

from brian.core.engine import Engine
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
from brian.external.file_store import FileStore
from brian.external.json_client import JsonClient
from brian.external.policy_reviewer import PolicyReviewer
from brian.protocol.client import Client


def build_engine(path: Path, source: str, model: Client[str, str]) -> Engine[str]:
    experiences = FileStore(path, JsonExperienceCodec())
    information = FileStore(path, JsonInformationCodec())
    knowledge = FileStore(path, JsonKnowledgeCodec())
    entities = FileStore(path, JsonEntityCodec())
    relationships = FileStore(path, JsonRelationshipCodec())

    interpreter = JsonClient(model, JsonTextCodec(), JsonMeaningCodec())
    reasoner = JsonClient(model, JsonPremisesCodec(), JsonConclusionsCodec())
    relater = JsonClient(model, JsonTextCodec(), JsonRelationsCodec())
    matcher = JsonClient(model, JsonLookupCodec(), JsonCuesCodec())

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
