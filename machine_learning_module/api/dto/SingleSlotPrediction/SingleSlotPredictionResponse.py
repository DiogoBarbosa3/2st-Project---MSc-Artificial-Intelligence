from pydantic import BaseModel


class SingleSlotPredictionResponse(BaseModel):
    store_id: int
    day: str
    slot: int
    predicted_items: int
