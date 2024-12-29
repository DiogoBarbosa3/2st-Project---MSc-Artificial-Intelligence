from machine_learning_module.api.dto.WeekPrediction.WeekPredictionResponse import SingleSlotPredictionResponse


class SingleSlotPredictionService:
    MODEL_PATH = 'machine_learning_module/api/models/SingleSlotModel.pkl'

    def predict(self, day: str, slot: int) -> SingleSlotPredictionResponse:
        # Talk with the time series data provider

        # Call the model

        # Return the prediction
        pass
