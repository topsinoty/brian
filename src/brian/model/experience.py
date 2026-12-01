"""What Brian encounters."""

from pydantic import BaseModel, ConfigDict, Field


class Experience[Data](BaseModel):
    """Data as it was encountered, before any interpretation.

    ``Data`` is what was encountered. The experience also keeps where the
    data came from and when it was encountered. ``id`` lets information
    refer back to the experience it was interpreted from.
    """

    model_config = ConfigDict(frozen=True)

    id: str
    data: Data = Field(description="what was encountered")
    source: str = Field(description="where it came from")
    encountered_at: str = Field(description="when it was encountered")
