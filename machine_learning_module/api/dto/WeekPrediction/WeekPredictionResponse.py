from machine_learning_module.api.dto.SingleSlotPrediction.SingleSlotPredictionResponse import \
    SingleSlotPredictionResponse
from pydantic import BaseModel

class WeekPredictionResponse(BaseModel):
    week: int
    year: int
    predictions: list[SingleSlotPredictionResponse]