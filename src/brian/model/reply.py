"""An agent's answer to a request Brian asked."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Reply:
    """The answer, and the conversation it belongs to.

    ``conversation`` identifies the conversation Brian asked in;
    ``answer`` is the agent's answer to the request.
    """

    conversation: str
    answer: str
