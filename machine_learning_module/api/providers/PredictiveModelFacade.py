import joblib
from threading import Lock

import pandas as pd

from machine_learning_module.api.Configurations import MODEL_PATH
from machine_learning_module.api.dto.PredictionMetrics.PredictionMetrics import PredictionMetrics


class PredictiveModelFacade:
    # Singleton implementation. Assures that only one instance of the class is created to avoid multiple model loads.
    _instance = None
    _lock = Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance.model = cls.load_predictive_model(MODEL_PATH)
        return cls._instance

    @staticmethod
    def load_predictive_model(model_path):
        try:
            return joblib.load(model_path)
        except FileNotFoundError:
            raise FileNotFoundError(
                f"The model was not found. Please make sure the file exists, with path: {model_path}")

    def get_prediction(self, prediction_metrics: PredictionMetrics):
        metrics_df = pd.DataFrame([prediction_metrics.metrics], columns=prediction_metrics.metrics_names)

        return self.model.predict(metrics_df)
