"""How a relater says entities relate."""

from typing import NamedTuple


class Relation(NamedTuple):
    """A link of some kind from one entity to another, by name.

    ``subject`` and ``target`` are entity names. ``holds`` is when the
    link holds. ``subject_cues`` and ``target_cues`` are other words that
    bring each entity to mind: aliases, pronouns, and attributes.
    """

    subject: str
    kind: str
    target: str
    holds: str
    subject_cues: tuple[str, ...]
    target_cues: tuple[str, ...]
