"""Cues are the set of cues a matcher finds in one question."""

from pydantic import BaseModel, ConfigDict, Field

from brian.model.cue import Cue


class Cues(BaseModel):
    """Cues are the set of cues a matcher finds in one question."""

    model_config = ConfigDict(frozen=True)

    cues: tuple[Cue, ...] = Field(description="the known entities the question is about; empty if none")
