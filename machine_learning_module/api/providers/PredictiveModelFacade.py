import pandas as pd
from threading import Lock

from machine_learning_module.api.dto.PredictionMetrics import PredictionMetrics


class PredictiveModelFacade:
    DEFAULT_MODEL_PATH = "./../artifacts/to_determine_later.csv"

    # Singleton implementation. Assures that only one instance of the class is created to avoid multiple model loads.
    _instance = None
    _lock = Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance.model = cls.load_predictive_model(cls._instance)
        return cls._instance

    def load_predictive_model(self):
        try:
            return pd.read_csv(self.DEFAULT_MODEL_PATH)
        except FileNotFoundError:
            raise FileNotFoundError(
                f"The model was not found. Please make sure the file exists, with path: {self.DEFAULT_MODEL_PATH}")

    def get_prediction(self, prediction_metrics: PredictionMetrics) -> float:
        # TODO: Implement the prediction logic here
        pass
