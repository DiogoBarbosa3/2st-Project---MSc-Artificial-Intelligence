from machine_learning_module.api.dto.SingleSlotPrediction.SingleSlotPredictionResponse import \
    SingleSlotPredictionResponse
from pydantic import BaseModel

class WeekPredictionResponse(BaseModel):
    predictions: list[SingleSlotPredictionResponse]