from typing import Union

from pydantic import BaseModel


class PredictionMetrics(BaseModel):
    values: Union[list[Union[float, int]], None]
