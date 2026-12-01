"""What Brian asks of a client."""

from pydantic import BaseModel, ConfigDict


class Request[Data](BaseModel):
    """A task and the data to work on.

    ``Data`` is what the client works on.
    """

    model_config = ConfigDict(frozen=True)

    task: str
    data: Data
