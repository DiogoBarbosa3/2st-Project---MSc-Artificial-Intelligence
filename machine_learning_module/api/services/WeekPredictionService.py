from machine_learning_module.api.dto.SingleSlotPrediction.SingleSlotPredictionResponse import \
    SingleSlotPredictionResponse
from machine_learning_module.api.dto.WeekPrediction.WeekPredictionResponse import WeekPredictionResponse
from machine_learning_module.api.services.SingleSlotPredictionService import SingleSlotPredictionService


class WeekPredictionService:

    def __init__(self):
        self.single_slot_prediction_service = SingleSlotPredictionService()

    def predict(self, week: int, year: int, stores: list[int]) -> WeekPredictionResponse:
        # Divide the week into days
        days_to_predict = self.get_days_associated_with_week(week, year)

        predictions = self.perform_predictions(days_to_predict, stores)

        return WeekPredictionResponse(week=week, year=year, predictions=predictions)

    def get_days_associated_with_week(self, week: int, year: int) -> list[str]:
        pass

    def perform_predictions(self, days_to_predict: list[str], stores: list[int]) -> list[SingleSlotPredictionResponse]:
        predictions = []
        for store in stores:
            for day in days_to_predict:
                for slot in range(1, 5):
                    prediction = self.single_slot_prediction_service.predict(day, slot, store)
                    predictions.append(prediction)
        return predictions
