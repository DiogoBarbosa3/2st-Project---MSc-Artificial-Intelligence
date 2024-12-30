from machine_learning_module.api.dto.SingleSlotPrediction.SingleSlotPredictionResponse import SingleSlotPredictionResponse
from machine_learning_module.api.providers.PredictionMetricsProvider import PredictionMetricsProvider
from machine_learning_module.api.providers.PredictiveModelFacade import PredictiveModelFacade


class SingleSlotPredictionService:
    MODEL_PATH = 'machine_learning_module/artifacts/TBD_NAME.pkl'

    def predict(self, day: str, store_id: int, slot: int) -> SingleSlotPredictionResponse:
        # Talk with the prediction metrics provider
        metrics_provider = PredictionMetricsProvider()
        prediction_metrics = metrics_provider.get_prediction_metrics_for_day_slot_store(store_id, day, slot)

        # Call the model facade
        model_facade = PredictiveModelFacade()
        predicted_items = model_facade.get_prediction(prediction_metrics)

        # Return the prediction
        return SingleSlotPredictionResponse(store_id=store_id, day=day, slot=slot, predicted_items=predicted_items)