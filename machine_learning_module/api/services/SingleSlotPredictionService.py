import numpy as np

from machine_learning_module.api.dto.SingleSlotPrediction.SingleSlotPredictionResponse import \
    SingleSlotPredictionResponse
from machine_learning_module.api.providers.metrics.PredictionMetricsProvider import PredictionMetricsProvider
from machine_learning_module.api.providers.PredictiveModelFacade import PredictiveModelFacade


class SingleSlotPredictionService:
    def __init__(self):
        self.metrics_provider = PredictionMetricsProvider()
        self.model_facade = PredictiveModelFacade()

    def predict(self, day: str, store_id: int, slot: int) -> SingleSlotPredictionResponse:
        prediction_metrics = self.metrics_provider.get_prediction_metrics_for_day_slot_store(store_id, day, slot)
        if prediction_metrics.value is None:
            return SingleSlotPredictionResponse(store_id=store_id, day=day, slot=slot, predicted_items=None,
                                                actual_items=None)

        actual_items = self.metrics_provider.get_actual_items_for_day_slot_store(store_id, day, slot)

        predicted_items = self.model_facade.get_prediction(prediction_metrics.value)
        print(f"Predicted items: {predicted_items}")

        # Return the prediction
        return SingleSlotPredictionResponse(store_id=store_id, day=day, slot=slot,
                                            predicted_items=self.round_down(predicted_items),
                                            actual_items=actual_items)

    @staticmethod
    def round_down(num):
        return np.floor(num).astype(int)
