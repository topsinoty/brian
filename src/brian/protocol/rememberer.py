"""Protocol for preserving experiences, information and knowledge in memory."""

from typing import Protocol

from brian.model.entity import Entity
from brian.model.experience import Experience
from brian.model.information import Information
from brian.model.knowledge import Knowledge


class Rememberer(Protocol):
    """Preserve what was encountered, what was understood, and what was established."""

    def remember_experience(self, experience: Experience) -> None:
        """
        Remember an experience. Every experience is remembered.

        :param experience: Experience to remember.
        :return: None.
        """
        ...

    def remember_information(self, information: Information) -> None:
        """
        Consider information for memory after it has been interpreted.

        :param information: Information to consider for memory.
        :return: None.
        """
        ...

    def remember_repeat(self, information: str, experience: str) -> None:
        """
        Remember that an experience repeats one already interpreted.

        :param information: ID of the information the experience repeats.
        :param experience: ID of the repeated experience.
        :return: None.
        """
        ...

    def remember_knowledge(self, knowledge: Knowledge) -> None:
        """
        Remember knowledge, or add its basis to the same knowledge already known.

        :param knowledge: Knowledge to remember.
        :return: None.
        """
        ...

    def remember_entity(self, entity: Entity) -> None:
        """
        Remember an entity, or add its knowledge to the same entity already known.

        :param entity: Entity to remember.
        :return: None.
        """
        ...
