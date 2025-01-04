from typing import Union

from pydantic import BaseModel


class SingleSlotPredictionResponse(BaseModel):
    store_id: int
    day: str
    slot: int
    predicted_items: Union[float, None]
    actual_items: Union[int, None]  # This field will be used to compare the predicted items with the actual items, of course,
    # in a real-world scenario, this field would not be available, but for the sake of comparisons to be made and added
    # to the final report, it is useful to have it.
