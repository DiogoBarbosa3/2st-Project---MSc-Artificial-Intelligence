import pandas as pd
from threading import Lock

from machine_learning_module.api.dto.PredictionMetrics import PredictionMetrics


class PredictionMetricsProvider:
    DEFAULT_HISTORICAL_DATA_PATH = "./../artifacts/july_to_december2024data.csv"

    # Singleton implementation. Assures that only one instance of the class is created to avoid multiple data loads.
    _instance = None
    _lock = Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance.historical_data = cls.load_historical_data(cls._instance)
        return cls._instance

    def load_historical_data(self):
        try:
            return pd.read_csv(self.DEFAULT_HISTORICAL_DATA_PATH)
        except FileNotFoundError:
            raise FileNotFoundError(
                f"The historical data was not found. Please make sure the file exists, with path: {self.DEFAULT_HISTORICAL_DATA_PATH}")

    def get_prediction_metrics_for_day_slot_store(self, store_id: int, day: str, slot: int) -> PredictionMetrics:
        # TODO: Implement this method
        pass
