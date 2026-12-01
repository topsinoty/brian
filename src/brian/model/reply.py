"""An agent's answer to a request Brian asked."""

from pydantic import BaseModel, ConfigDict, Field


class Reply(BaseModel):
    """The answer, and the conversation it belongs to."""

    model_config = ConfigDict(frozen=True)

    conversation: str = Field(description="the conversation id Brian named")
    answer: str = Field(description="only the JSON object Brian asked for")
