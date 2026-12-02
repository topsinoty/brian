"""An experience is an event in which Brian encounters data."""

from pydantic import BaseModel, ConfigDict, Field


class Experience[Data](BaseModel):
    """
    An experience is an event in which Brian encounters data.

    It keeps the data exactly as it came in, where it came from, and when
    it was encountered. ``Data`` is the type of the data.
    """

    model_config = ConfigDict(frozen=True)

    id: str
    data: Data = Field(description="the data as it was encountered")
    source: str = Field(description="the place or client the data came from")
    encountered_at: str = Field(description="the time the data was encountered")
