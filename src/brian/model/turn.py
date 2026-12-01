"""A turn is one step of a conversation between Brian and the agent that does its thinking."""

from pydantic import BaseModel, ConfigDict


class Turn(BaseModel):
    """
    A turn is one step of a conversation between Brian and the agent that
    does its thinking.

    ``text`` is a request for the agent while ``finished`` is False, and
    the final result once it is True. ``conversation`` identifies the
    conversation.
    """

    model_config = ConfigDict(frozen=True)

    conversation: str
    text: str
    finished: bool
