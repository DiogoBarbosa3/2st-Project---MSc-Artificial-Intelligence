from machine_learning_module.api.dto.SingleSlotPrediction.SingleSlotPredictionResponse import \
    SingleSlotPredictionResponse
from machine_learning_module.api.dto.WeekPrediction.WeekPredictionResponse import WeekPredictionResponse
from machine_learning_module.api.services.SingleSlotPredictionService import SingleSlotPredictionService
from datetime import datetime, timedelta


class WeekPredictionService:

    def __init__(self):
        self.single_slot_prediction_service = SingleSlotPredictionService()

    def predict(self, week: int, year: int, stores: list[int]) -> WeekPredictionResponse:
        # Divide the week into days
        days_to_predict = self.get_days_associated_with_week(week, year)

        predictions = self.perform_predictions(days_to_predict, stores)

        return WeekPredictionResponse(week=week, year=year, predictions=predictions)

    @staticmethod
    def get_days_associated_with_week(week: int, year: int) -> list[str]:
        # Get the first day of the year and calculate the first day of the ISO week
        first_day_of_week = datetime.strptime(f'{year} {week} 1', '%G %V %u')
        return [
            (first_day_of_week + timedelta(days=i)).strftime("%Y-%m-%d")
            for i in range(7)
        ]

    def perform_predictions(self, days_to_predict: list[str], stores: list[int]) -> list[SingleSlotPredictionResponse]:
        predictions = []
        for store in stores:
            for day in days_to_predict:
                for slot in range(1, 5):
                    prediction = self.single_slot_prediction_service.predict(day, slot, store)
                    predictions.append(prediction)
        return predictions
