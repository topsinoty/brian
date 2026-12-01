"""What a reasoner answers."""

from pydantic import BaseModel, ConfigDict, Field

from brian.model.conclusion import Conclusion


class Conclusions(BaseModel):
    """What a reasoner concluded."""

    model_config = ConfigDict(frozen=True)

    conclusions: tuple[Conclusion, ...] = Field(description="what is concluded; empty if nothing is")
