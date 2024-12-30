from fastapi import APIRouter, Path, Depends

from machine_learning_module.api.dto.SingleSlotPrediction.SingleSlotPredictionRequest import PredictionRequest
from machine_learning_module.api.dto.WeekPrediction.WeekPredictionRequest import WeekPredictionRequest
from machine_learning_module.api.services.SingleSlotPredictionService import SingleSlotPredictionService
from machine_learning_module.api.services.WeekPredictionService import WeekPredictionService

sitp_controller = APIRouter()

# Dependency injection
def get_single_slot_prediction_service():
    return SingleSlotPredictionService()

def get_week_prediction_service():
    return WeekPredictionService()


@sitp_controller.post("/stores/{store_id}/predict-day-slot")
async def predict_day_slot(
        request: PredictionRequest,
        store_id: int = Path(..., description="ID of the store", gt=0),
        single_slot_prediction_service: SingleSlotPredictionService = Depends(get_single_slot_prediction_service)):
    """
    Predict the number of items to be transacted for a specific store, day, and slot.
    """
    print(f"Predicting for store {store_id} on {request.day} at slot {request.slot}...")

    # TODO: return this once the service is implemented
    # single_slot_prediction_service.predict(request.day, store_id, request.slot)

    return {"store_id": store_id, "day": request.day, "slot": request.slot, "predicted_items": 0}


@sitp_controller.post("/stores/predict-week")
async def predict_week(
        request: WeekPredictionRequest,
        week_prediction_service=Depends(get_week_prediction_service)):
    """
    Predict the number of items to be transacted for all the slots of all the stores for a specific week.
    """
    print(f"Predicting for week {request.week} of year {request.year}...")

    # TODO: return this once the service is implemented
    # week_prediction_service.predict(request.year, request.week)

    return {"week": request.week, "year": request.year,
            "predictions": [
                {"store_id": 0,
                 "day": "2021-01-01",
                 "slot": 1,
                 "predicted_items": 0},
                {"store_id": 0,
                 "day": "2021-01-01",
                 "slot": 2,
                 "predicted_items": 0
                 }]}
