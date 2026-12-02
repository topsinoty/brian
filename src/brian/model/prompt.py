"""A prompt is a text given to a model, together with the schema its answer must match."""

from pydantic import BaseModel, ConfigDict


class Prompt(BaseModel):
    """
    A prompt is a text given to a model, together with the schema its
    answer must match.

    ``text`` states the task and the data. ``answer_schema`` is the JSON
    schema of the answer, for models that can be held to it.
    """

    model_config = ConfigDict(frozen=True)

    text: str
    answer_schema: dict
