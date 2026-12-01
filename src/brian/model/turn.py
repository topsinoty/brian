"""A step of a conversation with the agent that does Brian's thinking."""

from pydantic import BaseModel, ConfigDict


class Turn(BaseModel):
    """What Brian shows the agent next.

    ``conversation`` identifies the conversation. ``text`` is a request
    for the agent to answer, or the result once ``finished`` is True.
    """

    model_config = ConfigDict(frozen=True)

    conversation: str
    text: str
    finished: bool
