"""What a matcher answers."""

from pydantic import BaseModel, ConfigDict, Field

from brian.model.cue import Cue


class Cues(BaseModel):
    """The known entities a request is about."""

    model_config = ConfigDict(frozen=True)

    cues: tuple[Cue, ...] = Field(description="the known entities the request is about; empty if none")
