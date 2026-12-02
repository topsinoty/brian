import re
from uuid import NAMESPACE_OID, uuid5

ARTICLES = ("the", "a", "an")


def identify(kind: str, value: str) -> str:
    name = kind + ":" + value
    return str(uuid5(NAMESPACE_OID, name))


def words_of(text: str) -> tuple[str, ...]:
    return tuple(re.findall(r"\w+", text.lower()))


def canonical(name: str) -> str:
    words = words_of(name)

    if len(words) > 1 and words[0] in ARTICLES:
        words = words[1:]

    return " ".join(words)


def information_id(encountered: str) -> str:
    return identify("information", encountered)


def knowledge_id(statement: str) -> str:
    return identify("knowledge", statement)


def entity_id(name: str) -> str:
    return identify("entity", canonical(name))


def relationship_id(subject_id: str, kind: str, target_id: str) -> str:
    link = (subject_id, canonical(kind), target_id)
    return identify("relationship", repr(link))
