from pydantic import BaseModel


class PredictionRequest(BaseModel):
    day: str
    slot: int
