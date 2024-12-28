from pydantic import BaseModel, conint

class WeekPrediction(BaseModel):
    week: conint(ge=1, le=52)
    year: conint(ge=1900, le=2100)
