
from uuid import NAMESPACE_OID, uuid5

from brian.model.relation import Relation


def identify(kind: str, value: str) -> str:
    name = kind + ":" + value
    return str(uuid5(NAMESPACE_OID, name))


def information_id[Data](data: Data) -> str:
    return identify("information", repr(data))


def knowledge_id(statement: str) -> str:
    return identify("knowledge", statement)


def entity_id(name: str) -> str:
    return identify("entity", name)


def relationship_id(relation: Relation) -> str:
    link = (relation.subject, relation.kind, relation.target)
    return identify("relationship", repr(link))
