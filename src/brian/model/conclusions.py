"""Conclusions are the set of conclusions a reasoner proposes in one answer."""

from pydantic import BaseModel, ConfigDict, Field

from brian.model.conclusion import Conclusion


class Conclusions(BaseModel):
    """Conclusions are the set of conclusions a reasoner proposes in one answer."""

    model_config = ConfigDict(frozen=True)

    conclusions: tuple[Conclusion, ...] = Field(description="the conclusions that follow; empty if none do")
