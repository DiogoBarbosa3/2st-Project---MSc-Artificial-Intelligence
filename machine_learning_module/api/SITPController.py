from fastapi import APIRouter, Path

from machine_learning_module.api.dto.SinglesSlotPrediction.SingleSlotPredictionRequest import PredictionRequest

sitp_controller = APIRouter()


@sitp_controller.post("/stores/{store_id}/predict-day-slot")
async def predict_day_slot(
        request: PredictionRequest,
        store_id: int = Path(..., description="ID of the store", gt=0)):
    """
    Predict the number of items to be transacted for a specific store, day, and slot.
    """
    print(f"Predicting for store {store_id} on {request.day} at slot {request.slot}...")
    return {"store_id": store_id, "day": request.day, "slot": request.slot, "predicted_items": 0}
