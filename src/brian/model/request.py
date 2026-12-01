"""A request is a task Brian gives a client, together with the data to work on."""

from pydantic import BaseModel, ConfigDict


class Request[Data](BaseModel):
    """
    A request is a task Brian gives a client, together with the data to
    work on.

    ``Data`` is the type of the data.
    """

    model_config = ConfigDict(frozen=True)

    task: str
    data: Data
