from fastapi import APIRouter, Path, Depends
from typing import Optional

from machine_learning_module.Utils import load_dataframe_from_csv
from machine_learning_module.api.dto.SingleSlotPrediction.SingleSlotPredictionRequest import PredictionRequest
from machine_learning_module.api.dto.WeekPrediction.WeekPredictionRequest import WeekPredictionRequest
from machine_learning_module.api.services.SingleSlotPredictionService import SingleSlotPredictionService
from machine_learning_module.api.services.WeekPredictionService import WeekPredictionService
from machine_learning_module.api.services.StatsService import (stat_sales, stat_affluence)

sitp_controller = APIRouter()
DEFAULT_INPUT_DATASET_PATH = "machine_learning_module/artifacts/datasets/input_dataset.csv"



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

    return single_slot_prediction_service.predict(request.day, store_id, request.slot)


@sitp_controller.post("/stores/predict-week")
async def predict_week(
        request: WeekPredictionRequest,
        week_prediction_service=Depends(get_week_prediction_service)):
    """
    Predict the number of items to be transacted for all the slots of all the stores for a specific week.
    """
    print(f"Predicting for week {request.week} of year {request.year}...")

    return week_prediction_service.predict(request.week, request.year,request.stores)

@sitp_controller.get("/stats/sales")
async def stats_affluence(
        start_date: Optional[str] = None,
        end_date: Optional[str] = None):
    """
    Stats for the affluency.
    """
    input_data = load_dataframe_from_csv(DEFAULT_INPUT_DATASET_PATH)

    return stat_sales(input_data, start_date, end_date)

@sitp_controller.get("/stats/affluence")
async def stats_sales(
        start_date: Optional[str] = None,
        end_date: Optional[str] = None):
    """
    Stats for the sales.
    """
    input_data = load_dataframe_from_csv(DEFAULT_INPUT_DATASET_PATH)

    return stat_affluence(input_data, start_date, end_date)

