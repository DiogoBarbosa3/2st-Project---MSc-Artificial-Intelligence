from pydantic import BaseModel, conint

class WeekPredictionRequest(BaseModel):
    week: conint(ge=1, le=53)
    year: conint(ge=1900, le=2100)
    stores: list[int]
