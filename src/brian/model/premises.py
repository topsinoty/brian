"""What a reasoner reasons from."""

from typing import NamedTuple

from brian.model.information import Information
from brian.model.knowledge import Knowledge


class Premises(NamedTuple):
    """New information and what relating connected it to.

    ``related_information`` and ``related_knowledge`` are what is already
    known about the entities the new information mentions.
    """

    information: Information
    related_information: tuple[Information, ...]
    related_knowledge: tuple[Knowledge, ...]
