"""A reply is an agent's answer to a request Brian asked in a conversation."""

from pydantic import BaseModel, ConfigDict, Field


class Reply(BaseModel):
    """A reply is an agent's answer to a request Brian asked in a conversation."""

    model_config = ConfigDict(frozen=True)

    conversation: str = Field(description="the conversation id Brian named")
    answer: str = Field(description="only the JSON object Brian asked for")
