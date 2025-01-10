from typing import Union

from pydantic import BaseModel


class PredictionMetrics(BaseModel):
    metrics_names: list[str]
    metrics: list[Union[float, int]]


class PredictionMetricsOptional(BaseModel):
    value: Union[PredictionMetrics, None]
