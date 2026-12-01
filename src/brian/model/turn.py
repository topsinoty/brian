"""A step of a conversation with the agent that does Brian's thinking."""

from typing import NamedTuple


class Turn(NamedTuple):
    """What Brian shows the agent next.

    ``conversation`` identifies the conversation. ``text`` is a request
    for the agent to answer, or the result once ``finished`` is True.
    """

    conversation: str
    text: str
    finished: bool
